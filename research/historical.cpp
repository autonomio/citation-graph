#include <algorithm>
#include <array>
#include <atomic>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <mutex>
#include <limits>
#include <numeric>
#include <optional>
#include <stdexcept>
#include <string>
#include <thread>
#include <utility>
#include <vector>

using U32 = std::uint32_t;
using U64 = std::uint64_t;
using Wide = unsigned __int128;

struct Reader {
    FILE* file;
    std::array<char, 1 << 16> buffer;
    size_t at = 0, end = 0;
    explicit Reader(const char* path) : file(std::fopen(path, "rb")) {
        if (!file) throw std::runtime_error(std::string("Could not open ") + path);
    }
    ~Reader() { std::fclose(file); }
    int next() {
        if (at == end) {
            end = std::fread(buffer.data(), 1, buffer.size(), file);
            at = 0;
            if (!end) {
                if (std::ferror(file)) throw std::runtime_error("Input read failed");
                return EOF;
            }
        }
        return buffer[at++];
    }
    bool id(U32& value, char delimiter) {
        int byte = next();
        if (byte == EOF) return false;
        U64 parsed = 0;
        if (byte < '0' || byte > '9') throw std::runtime_error("Invalid paper ID");
        do {
            parsed = parsed * 10 + byte - '0';
            if (parsed >= UINT32_MAX) throw std::runtime_error("Paper ID exceeds range");
            byte = next();
        } while (byte >= '0' && byte <= '9');
        if (byte != delimiter) throw std::runtime_error("Unexpected CSV delimiter");
        value = static_cast<U32>(parsed);
        return true;
    }
};

struct Graph {
    std::vector<U32> offset;
    std::vector<U32> neighbor;
    explicit Graph(U32 size) : offset(size + 1, 0) {}
    U32 size() const { return static_cast<U32>(offset.size() - 1); }
    U32 degree(U32 u) const { return offset[u + 1] - offset[u]; }
};

template <typename Function>
void parallel(U32 work, U32 block, U32 workers, Function function) {
    std::atomic<U32> next{0};
    std::vector<std::thread> threads;
    for (U32 worker = 0; worker < workers; ++worker) {
        threads.emplace_back([&, worker] {
            function(worker, [&] { return next.fetch_add(block, std::memory_order_relaxed); }, work, block);
        });
    }
    for (auto& thread : threads) thread.join();
}

struct Paper {
    U32 id;
    U32 year;
    U32 publication_date = 0;
    bool eligible = true;
};

constexpr unsigned levels = 6;
struct Scores {
    std::array<U32, levels> reach{};
    std::array<double, levels> credit{};
};

class Search {
    const Graph& graph;
    const std::vector<double>& inverse_references;
    std::vector<U32> tagged, frontier, next;
    std::vector<double> mass;
    std::vector<U32> branch, shared;
    std::array<std::vector<U32>, levels> layers;
    U32 round = 0;

public:
    Search(const Graph& graph, const std::vector<double>& inverse_references, bool audit = false)
        : graph(graph), inverse_references(inverse_references), tagged(graph.size()), mass(graph.size()),
          branch(audit ? graph.size() : 0), shared(audit ? graph.size() : 0) {}

    Scores run(U32 seed, U32 ignore_citer = UINT32_MAX,
               bool audit = false, std::array<U32, levels>* dominant = nullptr,
               std::array<U32, levels>* dominant_id = nullptr, bool preserve_layers = false, unsigned max_hops = levels,
               double cutoff = 0, const std::array<std::vector<double>, levels>* walks = nullptr) {
        const U32 tag = (++round) << 3;
        tagged[seed] = tag;
        mass[seed] = 1;
        frontier.assign(1, seed);
        Scores scores;
        if (preserve_layers) for (auto& layer : layers) layer.clear();
        for (unsigned hop = 1; hop <= max_hops && !frontier.empty(); ++hop) {
            next.clear();
            const auto current = tag | hop;
            for (const U32 u : frontier) {
                for (U32 j = graph.offset[u]; j < graph.offset[u + 1]; ++j) {
                    const U32 v = graph.neighbor[j];
                    if (u == seed && v == ignore_citer) continue;
                    if ((tagged[v] & ~U32{7}) != tag) {
                        tagged[v] = current;
                        mass[v] = 0;
                        next.push_back(v);
                        if (audit) branch[v] = (hop == 1) ? v : branch[u];
                    }
                    if (tagged[v] == current) {
                        mass[v] += mass[u] * inverse_references[v];
                        if (audit && hop > 1 && branch[v] != branch[u]) branch[v] = UINT32_MAX;
                    }
                }
            }
            scores.reach[hop - 1] = static_cast<U32>(next.size());
            double weight = 0;
            for (U32 v : next) weight += mass[v];
            scores.credit[hop - 1] = weight;
            if (walks && cutoff > 0 && hop > 1 && hop < max_hops) {
                const auto& suffix = (*walks)[max_hops-hop];
                double bound = 0;
                for (U32 v : next) bound += mass[v] * suffix[v];
                if (bound * (1 + 1e-10) < cutoff) return {};
            }
            if (audit) {
                for (U32 v : next) {
                    const U32 first = branch[v];
                    if (first == UINT32_MAX) continue;
                    ++shared[first];
                    if (shared[first] > (*dominant)[hop - 1] ||
                        (shared[first] == (*dominant)[hop - 1] && first < (*dominant_id)[hop - 1])) {
                        (*dominant)[hop - 1] = shared[first];
                        (*dominant_id)[hop - 1] = first;
                    }
                }
                for (U32 v : next) {
                    if (branch[v] != UINT32_MAX) shared[branch[v]] = 0;
                }
            }
            if (preserve_layers) layers[hop - 1] = next;
            frontier.swap(next);
        }
        return scores;
    }

    std::pair<U32, double> strongest_branch(unsigned tier) {
        const U32 tag = round << 3;
        for (unsigned depth = tier; depth >= 1; --depth) {
            for (const U32 u : layers[depth - 1]) {
                double probability = (depth == tier) ? 1 : 0;
                if (depth < tier) {
                    const U32 next_tag = tag | (depth + 1);
                    for (U32 j = graph.offset[u]; j < graph.offset[u + 1]; ++j) {
                        const U32 v = graph.neighbor[j];
                        if (tagged[v] == next_tag) probability += mass[v] * inverse_references[v];
                    }
                }
                mass[u] = probability;
            }
        }
        U32 best = UINT32_MAX;
        double credit = 0;
        for (const U32 u : layers[0]) {
            const double candidate = inverse_references[u] * mass[u];
            if (candidate > credit || (candidate == credit && u < best)) {
                best = u;
                credit = candidate;
            }
        }
        return {best, credit};
    }
};

Graph before_2026(const Graph& inward, const std::vector<Paper>& papers) {
    const U32 n = inward.size();
    Graph earlier(n);
    for (U32 u = 0; u < n; ++u) {
        if (papers[u].year >= 2026) continue;
        for (U32 j = inward.offset[u]; j < inward.offset[u + 1]; ++j)
            if (papers[inward.neighbor[j]].year < 2026) ++earlier.offset[u + 1];
    }
    std::partial_sum(earlier.offset.begin(), earlier.offset.end(), earlier.offset.begin());
    earlier.neighbor.resize(earlier.offset.back());
    auto offset = earlier.offset;
    for (U32 u = 0; u < n; ++u) {
        if (papers[u].year >= 2026) continue;
        for (U32 j = inward.offset[u]; j < inward.offset[u + 1]; ++j) {
            const U32 v = inward.neighbor[j];
            if (papers[v].year < 2026) earlier.neighbor[offset[u]++] = v;
        }
    }
    return earlier;
}

int main(int argc, char** argv) {
    if (argc < 7) throw std::runtime_error("Usage: edges years dates quarantine workers smoothing [audit ids]");
    std::vector<Paper> papers;
    {
        Reader rows(argv[2]);
        U32 id, year;
        while (rows.id(id, ',')) {
            if (!rows.id(year, '\n') || year > 2021 || year == 0)
                throw std::runtime_error("Invalid candidate year");
            papers.push_back({id, year});
        }
    }
    const U32 n = static_cast<U32>(papers.size());
    if (!n || n >= (U32{1} << 29) - 1) throw std::runtime_error("Invalid vertex count");
    std::sort(papers.begin(), papers.end(), [](const Paper& a, const Paper& b) { return a.id < b.id; });
    constexpr U32 missing = UINT32_MAX;
    std::vector<U32> by_id(static_cast<size_t>(papers.back().id) + 1, missing);
    for (U32 u = 0; u < n; ++u) {
        if (by_id[papers[u].id] != missing) throw std::runtime_error("Duplicate vertex");
        by_id[papers[u].id] = u;
    }
    auto vertex = [&](U32 id) { return id < by_id.size() ? by_id[id] : missing; };
    auto listed = [&](const char* path, auto apply) {
        std::ifstream input(path);
        if (!input) throw std::runtime_error(std::string("Cannot open ") + path);
        return apply(input);
    };
    listed(argv[3], [&](auto& input) {
        U32 id, date;
        while (input >> id >> date) {
            const U32 u = vertex(id);
            if (u == missing) continue;
            papers[u].publication_date = date;
            papers[u].year = date / 10000;
            const U32 last_possible = date % 100 ? date : date + 31;
            if (last_possible >= 20220101) papers[u].eligible = false;
        }
    });
    U32 quarantine = 0;
    listed(argv[4], [&](auto& input) {
        U32 id;
        while (input >> id) {
            const U32 u = vertex(id);
            if (u != missing && papers[u].eligible) {
                papers[u].eligible = false;
                ++quarantine;
            }
        }
    });
    const auto workers = std::max(1, std::atoi(argv[5]));
    const double smoothing = std::stod(argv[6]);
    if (smoothing < 0) throw std::runtime_error("Smoothing must be nonnegative");
    Graph inward(n);
    std::vector<double> inverse_references(n);
    std::vector<U32> references(n), future_citers(n);
    U64 raw_edges = 0, outside_years = 0, outside_window = 0, incompatible = 0, exact_date_conflict = 0;
    {
        std::vector<std::pair<U32, U32>> edges;
        Reader input(argv[1]);
        U32 a, b;
        while (input.id(a, ',')) {
            if (!input.id(b, '\n') || a == b) throw std::runtime_error("Invalid citation edge");
            ++raw_edges;
            const U32 u = vertex(a), v = vertex(b);
            if (u != missing) ++references[u];
            if (u == missing || v == missing) { ++outside_years; continue; }
            const auto& citing = papers[u];
            const auto& cited = papers[v];
            if (!citing.eligible || !cited.eligible) { ++outside_window; continue; }
            if (citing.year < cited.year) { ++incompatible; continue; }
            const U32 citing_latest = citing.publication_date % 100 ? citing.publication_date : citing.publication_date + 31;
            const U32 cited_earliest = cited.publication_date % 100 ? cited.publication_date : cited.publication_date + 1;
            if (citing.publication_date && cited.publication_date && citing_latest < cited_earliest) {
                ++exact_date_conflict;
                continue;
            }
            ++inward.offset[v + 1];
            if (citing.year == 2026 && cited.year == 2025) ++future_citers[v];
            edges.emplace_back(u, v);
        }
        std::partial_sum(inward.offset.begin(), inward.offset.end(), inward.offset.begin());
        inward.neighbor.resize(edges.size());
        auto offset = inward.offset;
        for (const auto& [u, v] : edges) inward.neighbor[offset[v]++] = u;
        for (U32 u = 0; u < n; ++u)
            inverse_references[u] = references[u] ? 1.0 / (references[u] + smoothing) : 0;
    }
    const U32 eligible = static_cast<U32>(std::count_if(papers.begin(), papers.end(),
        [](const Paper& p) { return p.eligible; }));
    std::cout << "clean " << n << " " << eligible << " " << raw_edges << " "
              << outside_years << " " << outside_window << " " << incompatible << " "
              << exact_date_conflict << " " << inward.neighbor.size() << " " << quarantine << std::endl;
    std::cout.precision(17);
    if (argc > 7 && std::string(argv[7]) == "audit") {
        Search audit(inward, inverse_references, true);
        for (int i = 8; i < argc; ++i) {
            U32 id = static_cast<U32>(std::stoul(argv[i])), u = vertex(id);
            if (u == missing || !papers[u].eligible) continue;
            std::array<U32, levels> branch_count{}, branches{};
            branches.fill(missing);
            const auto orig = audit.run(u, missing, true, &branch_count, &branches);
            for (unsigned k = 0; k < levels; ++k) {
                U32 branch = branches[k];
                auto without = (branch != missing) ? audit.run(u, branch) : orig;
                std::cout << "audit " << id << " " << k + 1 << " " << orig.reach[k] << " " << orig.credit[k]
                          << " " << (branch == missing ? 0 : papers[branch].id) << " " << branch_count[k]
                          << " " << without.reach[k] << " " << without.credit[k] << '\n';
            }
        }
        return 0;
    }
    if (argc > 8 && (std::string(argv[7]) == "robust" || std::string(argv[7]) == "robust-holdout")) {
        std::ifstream candidates(argv[8]);
        if (!candidates) throw std::runtime_error("Cannot open robust-score candidates");
        const bool holdout_only = std::string(argv[7]) == "robust-holdout";
        const auto earlier = holdout_only ? before_2026(inward, papers) : Graph(0);
        Search scorer(holdout_only ? earlier : inward, inverse_references);
        U32 id;
        while (candidates >> id) {
            const U32 u = vertex(id);
            if (u == missing || !papers[u].eligible) continue;
            const auto base = scorer.run(u, missing, false, nullptr, nullptr, true);
            for (unsigned hop = 1; hop <= levels; ++hop) {
                if (!base.reach[hop - 1]) continue;
                const auto [v, credit] = scorer.strongest_branch(hop);
                if (credit > base.credit[hop - 1] * (1 + 1e-10))
                    throw std::runtime_error("Branch credit exceeds total credit");
                const double residual = credit >= base.credit[hop - 1] * (1-1e-12)
                    ? 0 : base.credit[hop - 1] - credit;
                std::cout << "robust " << hop << " " << id << " " << papers[u].year << " "
                          << base.reach[hop - 1] << " " << base.credit[hop - 1] << " "
                          << residual << " " << (v == missing ? 0 : papers[v].id) << " " << credit
                          << " " << future_citers[u] << '\n';
            }
        }
        return 0;
    }
    if (argc > 7 && std::string(argv[7]) == "peer-scores") {
        std::vector<std::uint8_t> depth(n, 0), next_depth(n, 0);
        for (unsigned hop = 1; hop < levels; ++hop) {
            parallel(n, 2048, workers, [&](U32, auto next, U32 end, U32 block) {
                for (U32 start; (start = next()) < end;) {
                    for (U32 u = start; u < std::min(end, start + block); ++u) {
                        unsigned maximum = 0;
                        for (U32 j = inward.offset[u]; j < inward.offset[u + 1]; ++j)
                            maximum = std::max(maximum, 1U + depth[inward.neighbor[j]]);
                        next_depth[u] = static_cast<std::uint8_t>(maximum);
                    }
                }
            });
            depth.swap(next_depth);
        }
        std::vector<std::uint8_t> max_tier(n, 0);
        U32 working = 0;
        for (U32 u = 0; u < n; ++u) {
            if (inward.degree(u) < 2) continue;
            unsigned first = 0, second = 0;
            for (U32 j = inward.offset[u]; j < inward.offset[u + 1]; ++j) {
                const unsigned bound = 1 + depth[inward.neighbor[j]];
                if (bound > first) {
                    second = first;
                    first = bound;
                } else second = std::max(second, bound);
            }
            max_tier[u] = static_cast<std::uint8_t>(second);
            ++working;
        }
        std::cerr << "Scoring " << working << " targets with at least two direct citers" << std::endl;
        std::vector<Scores> scores(n);
        std::atomic<U32> done{0};
        parallel(n, 128, workers, [&](U32, auto next, U32 end, U32 block) {
            Search scorer(inward, inverse_references);
            for (U32 start; (start = next()) < end;) {
                for (U32 u = start; u < std::min(end, start + block); ++u) {
                    if (!max_tier[u]) continue;
                    auto score = scorer.run(u, missing, false, nullptr, nullptr, true, max_tier[u]);
                    for (unsigned hop = 1; hop <= max_tier[u]; ++hop) {
                        if (!score.reach[hop - 1]) continue;
                        const auto [v, credit] = scorer.strongest_branch(hop);
                        const double total = score.credit[hop - 1];
                        if (credit > total * (1 + 1e-10)) {
                            throw std::runtime_error("Branch credit exceeds total credit");
                        }
                        score.credit[hop - 1] = credit >= total * (1 - 1e-12) ? 0 : total - credit;
                    }
                    scores[u] = score;
                    const U32 marked = 1 + done.fetch_add(1, std::memory_order_relaxed);
                    if (marked % 50000 == 0) std::cerr << "Scored " << marked << " of " << working << std::endl;
                }
            }
        });
        U32 rows = 0;
        for (U32 u = 0; u < n; ++u) {
            const auto& score = scores[u];
            if (score.credit[0] == 0) continue;
            std::cout << papers[u].id << '\t' << papers[u].year;
            for (unsigned h = 0; h < levels; ++h) {
                std::cout << '\t' << score.reach[h] << '\t' << score.credit[h];
            }
            std::cout << '\n';
            ++rows;
        }
        std::cout << "complete " << rows << std::endl;
        return 0;
    }
    if (argc > 8 && std::string(argv[7]) == "cohort-leaders") {
        std::vector<U32> masks(n, 0);
        listed(argv[8], [&](auto& input) {
            U32 id, mask;
            while (input >> id >> mask) {
                const U32 u = vertex(id);
                if (u != missing) masks[u] = mask;
            }
        });
        if (argc > 9) {
            listed(argv[9], [&](auto& input) {
                U32 id;
                while (input >> id) {
                    const U32 u = vertex(id);
                    if (u != missing) masks[u] = 0;
                }
            });
        }
        constexpr U32 field_count = 32;
        constexpr U32 group_count = 2022 * field_count;
        const U32 minimum_peers = argc > 10 ? std::stoul(argv[10]) : 200;
        const size_t limit = argc > 11 ? std::stoul(argv[11]) : 4;
        auto group = [&](U32 u, U32 bit) { return papers[u].year * field_count + bit; };
        auto for_labels = [&](U32 u, auto apply) {
            for (U32 mask = masks[u]; mask; mask &= mask - 1) {
                apply(group(u, static_cast<U32>(__builtin_ctz(mask))));
            }
        };
        struct Entry {
            U32 vertex;
            U32 reach;
            double score;
        };
        struct Cohort {
            std::vector<double> bounds;
            std::vector<Entry> top;
            double reference = 0;
        };
        const auto prefer = [&](const Entry& a, const Entry& b) {
            if (a.score != b.score) return a.score > b.score;
            return papers[a.vertex].id < papers[b.vertex].id;
        };
        const U32 first_tier = argc > 12 ? std::stoul(argv[12]) : 1;
        std::array<std::vector<double>, levels> paths;
        paths[0].assign(n, 1);
        std::vector<double> next_walks(n), upper(n);
        for (unsigned tier = 1; tier <= levels; ++tier) {
            const auto& walks = paths[tier-1];
            parallel(n, 512, workers, [&](U32, auto next, U32 end, U32 block) {
                for (U32 start; (start = next()) < end;) {
                    for (U32 u = start; u < std::min(end, start + block); ++u) {
                        double total = 0, largest = 0;
                        for (U32 j = inward.offset[u]; j < inward.offset[u + 1]; ++j) {
                            const U32 v = inward.neighbor[j];
                            const double weight = walks[v] * inverse_references[v];
                            total += weight;
                            largest = std::max(largest, weight);
                        }
                        next_walks[u] = total;
                        upper[u] = total - largest;
                    }
                }
            });
            if (tier < levels) paths[tier] = next_walks;
            if (tier < first_tier) continue;
            std::vector<Cohort> cohorts(group_count);
            for (U32 u = 0; u < n; ++u) {
                const double bound = upper[u];
                if (bound <= 0) continue;
                for_labels(u, [&](U32 g) { cohorts[g].bounds.push_back(bound); });
            }
            U32 supported = 0;
            for (auto& cohort : cohorts) {
                auto& bounds = cohort.bounds;
                if (bounds.size() < minimum_peers) continue;
                auto p95 = bounds.begin() + (95*bounds.size()+99)/100 - 1;
                std::nth_element(bounds.begin(), p95, bounds.end());
                cohort.reference = *p95;
                ++supported;
            }
            std::vector<std::atomic<double>> floor(group_count);
            for (auto& value : floor) value.store(0, std::memory_order_relaxed);
            std::vector<U32> order;
            for (U32 u = 0; u < n; ++u) {
                if (upper[u] <= 0) continue;
                bool matched = false;
                for_labels(u, [&](U32 g) { matched |= cohorts[g].reference > 0; });
                if (matched) order.push_back(u);
            }
            std::sort(order.begin(), order.end(), [&](U32 a, U32 b) {
                return upper[a] != upper[b] ? upper[a] > upper[b] : papers[a].id < papers[b].id;
            });
            std::mutex gate;
            std::atomic<U32> evaluated{0};
            parallel(static_cast<U32>(order.size()), 1, workers, [&](U32, auto next, U32 end, U32) {
                Search scorer(inward, inverse_references);
                for (U32 j; (j = next()) < end;) {
                    const U32 u = order[j];
                    const double bound = upper[u] + next_walks[u]*1e-10;
                    double cutoff = std::numeric_limits<double>::infinity();
                    for_labels(u, [&](U32 g) {
                        if (cohorts[g].reference > 0) cutoff = std::min(cutoff, floor[g].load(std::memory_order_relaxed));
                    });
                    if (bound < cutoff) continue;
                    const auto counts = scorer.run(u, missing, false, nullptr, nullptr, true, tier, cutoff, &paths);
                    const double total = counts.credit[tier - 1];
                    if (total <= 0) continue;
                    const double largest = scorer.strongest_branch(tier).second;
                    const double exact = largest >= total * (1 - 1e-12) ? 0 : total - largest;
                    if (exact > bound) throw std::runtime_error("Exact score exceeded the walk upper bound");
                    const U32 done = 1 + evaluated.fetch_add(1,std::memory_order_relaxed);
                    if (done % 5000 == 0) std::cerr << "Tier " << tier << " scored " << done << std::endl;
                    if (exact <= 0) continue;
                    const Entry entry{u, counts.reach[tier - 1], exact};
                    std::lock_guard<std::mutex> lock(gate);
                    for_labels(u, [&](U32 g) {
                        auto& cohort = cohorts[g];
                        if (cohort.reference == 0) return;
                        auto& top = cohort.top;
                        if (top.size() == limit && !prefer(entry, top.back())) return;
                        top.insert(std::lower_bound(top.begin(), top.end(), entry, prefer), entry);
                        if (top.size() > limit) top.pop_back();
                        if (top.size() == limit) floor[g].store(top.back().score, std::memory_order_relaxed);
                    });
                }
            });
            std::cout << "groups " << tier << " " << supported << " " << order.size() << " " << evaluated << std::endl;
            for (U32 g = 0; g < group_count; ++g) {
                if (cohorts[g].reference == 0) continue;
                const auto& c = cohorts[g];
                std::cout << "group " << tier << " " << g % field_count << " " << g / field_count
                          << " " << c.bounds.size() << " " << c.reference << " " << c.top.size() << '\n';
                for (size_t j = 0; j < c.top.size(); ++j) {
                    const auto& e = c.top[j];
                    std::cout << "leader " << tier << " " << g % field_count << " " << g / field_count << " "
                              << j + 1 << " " << papers[e.vertex].id << " " << e.reach << " " << e.score
                              << " " << masks[e.vertex] << '\n';
                }
            }
            std::cout << "tier_complete " << tier << std::endl;
        }
        return 0;
    }
    const auto top_by_tier = [&](const std::vector<Scores>& results, const char* mode, size_t limit) {
        std::vector<U32> order;
        const bool holdout = std::string(mode) == "holdout";
        for (unsigned tier = 0; tier < levels; ++tier) {
            for (bool weighted : {false, true}) {
                order.clear();
                for (U32 u = 0; u < n; ++u)
                    if (results[u].reach[tier] && (!holdout || papers[u].year == 2025))
                        order.push_back(u);
                const auto better = [&](U32 a, U32 b) {
                    if (weighted && results[a].credit[tier] != results[b].credit[tier])
                        return results[a].credit[tier] > results[b].credit[tier];
                    if (results[a].reach[tier] != results[b].reach[tier])
                        return results[a].reach[tier] > results[b].reach[tier];
                    return papers[a].id < papers[b].id;
                };
                const auto count = std::min(limit, order.size());
                std::partial_sort(order.begin(), order.begin() + count, order.end(), better);
                for (size_t rank = 0; rank < count; ++rank) {
                    const auto u = order[rank];
                    std::cout << mode << " " << (weighted ? "weighted" : "count") << " " << tier + 1 << " "
                              << rank + 1 << " " << papers[u].id << " "
                              << papers[u].year << " " << results[u].reach[tier] << " " << results[u].credit[tier]
                              << " " << future_citers[u] << '\n';
                }
            }
        }
        std::cout << "complete " << mode << std::endl;
    };
    const auto compute = [&](const Graph& graph) {
        std::vector<Scores> results(n);
        parallel(n, 128, workers, [&](U32, auto next, U32 end, U32 block) {
            Search scorer(graph, inverse_references);
            for (U32 first; (first = next()) < end;) {
                for (U32 u = first; u < std::min(end, first + block); ++u)
                    if (graph.degree(u)) results[u] = scorer.run(u);
            }
        });
        return results;
    };
    const bool holdout_only = argc > 7 && std::string(argv[7]) == "holdout-only";
    if (!holdout_only) top_by_tier(compute(inward), "rank", 250);

    const auto earlier = before_2026(inward, papers);
    std::cout << "holdout_edges " << earlier.neighbor.size() << std::endl;
    top_by_tier(compute(earlier), "holdout", holdout_only ? 250 : 100);
}
