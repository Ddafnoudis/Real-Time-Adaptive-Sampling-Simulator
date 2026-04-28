#include <iostream>
#include <vector>
#include <string>
#include <iterator>
#include <numeric>

using namespace std;

/*Automatically read a list of numbers from an input source
and store them in a C++ container for processing*/ 

/*Data container: std::vector<double>.
Define a vector that can automatically expand as more data are added
double: Refers to the float64 for high accuracy.
signal_chunk: Name given to the specific vector
 */

 /*std::cin = standard input stream
 */

// Define the main function that will return an integet int main(){}
int main() {
    // Read all incoming signal data into a vector
    // This reads doubles until the Python pipe is closed (EOF)
    std::vector<double> signal_chunk{std::istream_iterator<double>(std::cin),
    std::istream_iterator<double>()};

    if (signal_chunk.empty()){
        return 0;
    }
}
