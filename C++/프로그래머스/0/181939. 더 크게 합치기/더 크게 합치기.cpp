#include <string>
#include <vector>

using namespace std;

int solution(int a, int b) {
    int answer = 0;
    string A = to_string(a);
    string B = to_string(b);
    string n = A + B;
    string m = B + A;
    int N = stoi(n);
    int M = stoi(m);
    if ( N> M) {
        answer = N;
    } else {
        answer = M;
    }
    return answer;
}