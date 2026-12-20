// signal_processor.cpp
// Streaming "Read Until" simulator.
//
// Protocol (line-based, over stdin/stdout):
//   stdin  : first line  = reference chunk  (space-separated pA values)
//            every later line = one incoming chunk (space-separated pA values)
//   stdout : first an ack line "reference n=<len>"
//            then one line per chunk:
//              "mean=<pA> dtw=<normalized distance> decision=KEEP|EJECT"
//
// Both chunk and reference are z-normalized before comparison, so absolute
// pA offset/scale do not dominate; DTW measures squiggle *shape* similarity.
//
// Build:  g++ -O2 -std=c++17 -o bin/signal_processor scripts/signal_processor.cpp
// Usage:  ./bin/signal_processor [threshold=0.35] [band=50]
//           threshold : DTW distance above which a chunk is ejected
//           band      : Sakoe-Chiba band width (|i-j| <= band); -1 disables

#include <sstream>
#include <cmath>
#include <algorithm>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <limits>
#include <numeric>
#include <string>
#include <vector>
#include <iterator>

namespace {

using Signal = std::vector<double>;

// Parse one line of space-separated numbers into the signal vector
bool parse_chunk(const std::string& line, Signal& out) {
    out.clear();
    std::istringstream iss(line);
    double v;
    while (iss >> v) out.push_back(v);
    return !out.empty();
}

// Z-normalize the signal: subtract the mean and divide by the standard deviation
// (so chunks with different pA offsets/scales are compared by shape only)
void z_normalize(Signal& s) {
    const double n = static_cast<double>(s.size());
    const double mean = std::accumulate(s.begin(), s.end(), 0.0) / n;
    double var = 0.0;
    for (double x : s) var += (x - mean) * (x - mean);
    double sd = std::sqrt(var / n);
    if (sd < 1e-12) sd = 1.0;  // flat chunk: leave values as-is
    for (double& x : s) x = (x - mean) / sd;
}

// Classic DTW with a Sakoe-Chiba band; rolling rows keep memory at O(m).
double dtw(const Signal& a, const Signal& b, int band) {
    const size_t n = a.size();
    const size_t m = b.size();
    const double INF = std::numeric_limits<double>::infinity();

    if (band < 0 || band > static_cast<int>(std::max(n, m))) {
        band = static_cast<int>(std::max(n, m));  // effectively unconstrained
    }

    std::vector<double> prev(m + 1, INF);
    std::vector<double> curr(m + 1);
    prev[0] = 0.0;

    for (size_t i = 1; i <= n; ++i) {
        std::fill(curr.begin(), curr.end(), INF);
        const int lo = std::max(1, static_cast<int>(i) - band);
        const int hi = std::min(static_cast<int>(m), static_cast<int>(i) + band);
        for (int j = lo; j <= hi; ++j) {
            const double best =
                std::min(prev[j], std::min(prev[j - 1], curr[j - 1]));
            if (!std::isfinite(best)) continue;
            curr[j] = std::fabs(a[i - 1] - b[j - 1]) + best;
        }
        std::swap(prev, curr);
    }
    return prev[m];  // INF if no alignment path exists within the band
}

}  // namespace

int main(int argc, char** argv) {
    // Threshold: a chunk is KEPT if its DTW distance is below this value
    double threshold = 0.35;
    if (argc > 1) threshold = atof(argv[1]);  // 1st terminal argument = threshold

    // Band: maximum |i-j| allowed in the DTW alignment (speed limit)
    int band = 50;
    if (argc > 2) band = atoi(argv[2]);       // 2nd terminal argument = band width

    Signal reference;             // Signal of the first chunk (the reference squiggle)
    bool have_reference = false;  // Becomes true once the first chunk is read
    std::string line;             // Holds one line from std::cin (= one chunk)

    // Read chunk by chunk: each line of numbers is one signal chunk
    // (instead of consuming the entire stream at once)
    while (std::getline(std::cin, line)) {
        // Parse the numbers of this line into a vector
        Signal signal_chunk;
        if (!parse_chunk(line, signal_chunk)){
            continue;  // Skip blank lines instead of terminating
        }

        // Mean signal (pA) of the chunk: sum of values divided by their number
        double mean = std::accumulate(signal_chunk.begin(),
                                      signal_chunk.end(), 0.0) / signal_chunk.size();

        if (!have_reference) {
            // First chunk received = reference (e.g. control_rep1), no decision yet
            reference = signal_chunk;
            z_normalize(reference);   // Normalize the reference squiggle
            have_reference = true;
            std::cout << "reference n=" << signal_chunk.size() << std::endl;
            continue;  // Skip to the next chunk
        }

        // Compare squiggle SHAPE to the reference (normalized DTW distance)
        z_normalize(signal_chunk);
        double distance = dtw(reference, signal_chunk, band) / signal_chunk.size();

        // Decision: KEEP if the chunk shape resembles the reference, else EJECT
        // (this simulates ONT Read Until ejecting non-target strands)
        if (distance <= threshold) {
            std::cout << "mean=" << mean << " dtw=" << distance
                      << " decision=KEEP" << std::endl;
        } else {
            std::cout << "mean=" << mean << " dtw=" << distance
                      << " decision=EJECT" << std::endl;
        }
    }
    return 0;
}