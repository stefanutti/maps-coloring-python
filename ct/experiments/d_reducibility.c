/* Check that configurations are D-reducible, with ring sizes up to 16.

   Input, one configuration per line: a number, the ring size and the number of
   faces, then the degree and the neighbors of every face. Neighbors below the
   ring size are the faces around the configuration, in cyclic order. The
   others are its own faces.
   Output: the three numbers, the words of the outgoing edges that extend, up
   to the names of the colors, then the number of words of each level from one
   on, and at last "left" with the number of words without a level. The
   configuration is D-reducible when nothing is left.

   A word gives the colors 0, 1, 2 to the outgoing edges. It is alive while it
   has no level. In every round, for each set P of positions, the words whose
   other positions have the third color are a bit set over the subsets of P. A
   word stays alive for P when some planar pairing of P switches it only to
   words alive. The pairings are visited as a tree, one chain at a time.
   See docs/proof/short_separating_cycles-v1.md. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_RING 16
#define MAX_FACES 40
#define MAX_DEGREE 24

typedef uint64_t u64;
typedef struct { uint8_t depth, i, j; int skip; } Node;

/* Chains (i, j) of the planar pairings of p points, in depth-first order. */
static Node *tree[MAX_RING + 1];
static int tree_size[MAX_RING + 1], tree_room[MAX_RING + 1];
/* Base-three value of a set of positions. */
static uint32_t ternary[1 << MAX_RING];
static uint8_t *alive;
static uint32_t *leaving;
static size_t leaving_size;

static int ring, faces, degree[MAX_FACES], neighbors[MAX_FACES][MAX_DEGREE];
static int order[MAX_FACES], earlier_size[MAX_FACES], earlier[MAX_FACES][MAX_DEGREE];
static int color[MAX_RING + MAX_FACES];
static u64 extending;

static void grow(int p, uint32_t open, int *mate, int depth) {
    if (open) {
        int i = __builtin_ctz(open);
        for (int j = i + 1; j < p; j += 2) {
            int planar = open >> j & 1;
            for (int k = i + 1; k < j && planar; k++)
                planar = mate[k] < 0 || (mate[k] > i && mate[k] < j);
            if (planar) {
                if (tree_size[p] == tree_room[p]) {
                    tree_room[p] = tree_room[p] ? 2 * tree_room[p] : 64;
                    tree[p] = realloc(tree[p], tree_room[p] * sizeof(Node));
                }
                int at = tree_size[p]++;
                mate[i] = j, mate[j] = i;
                grow(p, open & ~(1u << i) & ~(1u << j), mate, depth + 1);
                mate[i] = mate[j] = -1;
                tree[p][at] = (Node){depth, i, j, tree_size[p]};
            }
        }
    }
}

/* Color the faces of the configuration from the k-th on. */
static int extends_inside(int k) {
    if (k == faces) return 1;
    int used = 0;
    for (int a = 0; a < earlier_size[k]; a++) used |= 1 << color[earlier[k][a]];
    for (int c = 0; c < 4; c++) {
        color[order[k]] = c;
        if (!(used >> c & 1) && extends_inside(k + 1)) return 1;
    }
    return 0;
}

static uint32_t code(uint32_t ones, uint32_t twos) { return ternary[ones] + 2 * ternary[twos]; }

/* Remove a word with all the names of its colors. */
static void remove_word(uint32_t a, uint32_t b, uint32_t c) {
    alive[code(a, b)] = alive[code(b, a)] = alive[code(a, c)] = 0;
    alive[code(c, a)] = alive[code(b, c)] = alive[code(c, b)] = 0;
}

/* Visit the words up to the names of the colors and remove those that extend. */
static void visit_words(int position, int used, uint32_t *sets) {
    if (position == ring - 1) {
        /* The last edge closes the circle at the first face around, of color 0. */
        int last = color[ring - 1];
        if (last && last - 1 <= used) {
            sets[last - 1] |= 1u << position;
            if (extends_inside(0)) {
                extending++;
                remove_word(sets[0], sets[1], sets[2]);
            }
            sets[last - 1] &= ~(1u << position);
        }
    } else {
        for (int c = 0; c <= used && c < 3; c++) {
            color[position + 1] = color[position] ^ (c + 1);
            sets[c] |= 1u << position;
            visit_words(position + 1, used < c + 1 ? c + 1 : used, sets);
            sets[c] &= ~(1u << position);
        }
    }
}

/* Collect the words that some choice of two colors brings to a lower level. Return the number of words alive. */
static u64 sweep(void) {
    static const u64 low[6] = {0x5555555555555555ULL, 0x3333333333333333ULL, 0x0F0F0F0F0F0F0F0FULL,
                               0x00FF00FF00FF00FFULL, 0x0000FFFF0000FFFFULL, 0x00000000FFFFFFFFULL};
    static u64 closed[MAX_RING / 2 + 2][1 << (MAX_RING - 6)], kept[1 << (MAX_RING - 6)];
    static uint32_t subset[1 << MAX_RING];
    uint32_t full = (1u << ring) - 1;
    u64 count = 0;
    leaving_size = 0;
    for (uint32_t P = 0; P <= full; P++) {
        int p = __builtin_popcount(P), words = p > 6 ? 1 << (p - 6) : 1, any = 0;
        if (p & 1) continue;                      /* The chains pair the positions. */
        uint32_t base = 2 * ternary[full & ~P], x = 0, n = 0;
        memset(closed[0], 0, words * sizeof(u64));
        do {                                      /* The subsets of P in increasing order. */
            subset[n] = x;
            if (((__builtin_popcount(x) ^ ring) & 1) == 0 && alive[base + ternary[x]]) {
                closed[0][n >> 6] |= 1ULL << (n & 63);
                any = 1, count++;
            }
            n++, x = (x - P) & P;
        } while (x);
        if (!any) continue;
        memset(kept, 0, words * sizeof(u64));
        if (p == 0) kept[0] = closed[0][0];
        /* closed[d] has the subsets that stay alive under the switches of the first d chains. */
        for (int k = 0; k < tree_size[p];) {
            Node node = tree[p][k];
            int ends[2] = {node.i, node.j}, high = 0;
            for (int e = 0; e < 2; e++) if (ends[e] >= 6) high ^= 1 << (ends[e] - 6);
            u64 some = 0;
            for (int w = 0; w < words; w++) {
                u64 v = closed[node.depth][w ^ high];
                for (int e = 0; e < 2; e++) if (ends[e] < 6)
                    v = (v >> (1 << ends[e]) & low[ends[e]]) | (v & low[ends[e]]) << (1 << ends[e]);
                some |= closed[node.depth + 1][w] = closed[node.depth][w] & v;
            }
            if (!some) {
                k = node.skip;
            } else {
                k++;
                if (node.depth == p / 2 - 1) {
                    u64 left = 0;
                    for (int w = 0; w < words; w++) {
                        kept[w] |= closed[p / 2][w];
                        left |= closed[0][w] & ~kept[w];
                    }
                    if (!left) break;
                }
            }
        }
        for (int w = 0; w < words; w++)
            for (u64 bits = closed[0][w] & ~kept[w]; bits; bits &= bits - 1) {
                uint32_t y = subset[w * 64 + __builtin_ctzll(bits)];
                leaving[leaving_size++] = y;
                leaving[leaving_size++] = P & ~y;
            }
    }
    return count;
}

static int read_configuration(int *number) {
    if (scanf("%d %d %d", number, &ring, &faces) != 3) return 0;
    int done[MAX_RING + MAX_FACES] = {0};
    if (ring < 2 || ring > MAX_RING || faces < 1 || faces > MAX_FACES) exit(2);
    for (int i = 0; i < ring; i++) done[i] = 1;
    for (int v = 0; v < faces; v++) {
        if (scanf("%d", &degree[v]) != 1 || degree[v] < 1 || degree[v] > MAX_DEGREE) exit(2);
        for (int a = 0; a < degree[v]; a++)
            if (scanf("%d", &neighbors[v][a]) != 1 || neighbors[v][a] < 0 || neighbors[v][a] >= ring + faces) exit(2);
    }
    /* Color first the faces with more neighbors already colored. */
    for (int k = 0; k < faces; k++) {
        int best = -1, most = -1;
        for (int v = 0; v < faces; v++) if (!done[ring + v]) {
            int known = 0;
            for (int a = 0; a < degree[v]; a++) known += done[neighbors[v][a]];
            if (known > most) most = known, best = v;
        }
        order[k] = ring + best, earlier_size[k] = 0;
        for (int a = 0; a < degree[best]; a++)
            if (done[neighbors[best][a]]) earlier[k][earlier_size[k]++] = neighbors[best][a];
        done[ring + best] = 1;
    }
    return 1;
}

int main(void) {
    int number, mate[MAX_RING];
    uint32_t largest = 1;
    memset(mate, -1, sizeof mate);
    for (int i = 0; i < MAX_RING; i++) largest *= 3;
    alive = malloc(largest);
    leaving = malloc((size_t)largest * 2 + 64);  /* Two sets for a quarter of the words. */
    for (uint32_t s = 0; s < 1u << MAX_RING; s++)
        for (uint32_t i = 0, w = 1; i < MAX_RING; i++, w *= 3) if (s >> i & 1) ternary[s] += w;
    for (int p = 2; p <= MAX_RING; p += 2) grow(p, (1u << p) - 1, mate, 0);
    while (read_configuration(&number)) {
        uint32_t words = 1, full = (1u << ring) - 1, sets[3] = {0, 0, 0};
        for (int i = 0; i < ring; i++) words *= 3;
        memset(alive, 1, words);
        extending = 0, color[0] = 0;
        visit_words(0, 0, sets);
        printf("%d %d %d %llu", number, ring, faces, (unsigned long long)extending);
        u64 before = sweep(), now = before;
        do {
            before = now;
            for (size_t k = 0; k < leaving_size; k += 2)
                remove_word(leaving[k], leaving[k + 1], full & ~leaving[k] & ~leaving[k + 1]);
            now = sweep();
            if (now < before) printf(" %llu", (unsigned long long)(before - now));
        } while (now && now < before);
        printf(" left %llu\n", (unsigned long long)now);
        fflush(stdout);
    }
    return 0;
}
