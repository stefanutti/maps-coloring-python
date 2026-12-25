/*
 * kempe_classes.c - Tait colourings and Kempe classes of cubic multigraphs.
 *
 * Build:  cc -O2 -o kempe_classes kempe_classes.c
 *
 * Reads graphs from standard input, one after another, until end of file:
 *
 *     n m t
 *     u v        (m lines: the ends of edges 0 .. m-1; vertices 0 .. n-1)
 *     x y        (t lines: pairs of edge ids; y = -1 marks a pair that is
 *                 always good, as for a merger across a digon)
 *
 * Colourings are counted up to the names of the colours: the three edges of
 * vertex 0, in the order in which they first appear in the input, get colours
 * 0, 1, 2.  For each graph the program writes
 *
 *     N K
 *     size g_1 ... g_t      (K lines, one per Kempe class)
 *
 * N is the number of Tait colourings up to names, K the number of Kempe
 * classes, size the number of colourings in a class and g_i the number of
 * them in which pair i is good: both edges lie on one two-coloured cycle
 * whose two colours include the colours of both edges.
 *
 * Ring mode: a header "n m -r" (negative third number) is followed by the m
 * edges and then by one line with r edge ids, the ring edges in cyclic order.
 * Each ring edge has one end of degree one (a free end); every other vertex
 * has degree three, vertex 0 included.  Two-coloured components are then
 * cycles or paths between free ends, and switching any of them is allowed.
 * For each class the program writes "size w c_1 ... c_w": the class size and
 * the w distinct ring words of the class, each a string of r digits with the
 * colours renamed in order of first appearance along the ring.
 *
 * A Kempe switch exchanges the two colours on one two-coloured cycle.  When a
 * pair of colours forms a single cycle, switching it only renames the colours,
 * so it is skipped.  Every renaming is a product of switches, so working up to
 * names does not change the classes.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int n, m, t;
static int *eu, *ev;
static int (*inc)[3];
static int *deg;
static int *order;
static signed char *col;
static unsigned char *used;
static int *px, *py;
static int ring_mode, rlen, *ring;

static unsigned char *store;
static long ncol, cap;
static const long MAX_COLOURINGS = 30000000L;
static int overflow;

static void die(const char *msg)
{
    fprintf(stderr, "kempe_classes: %s\n", msg);
    exit(1);
}

static void record(void)
{
    if (ncol >= MAX_COLOURINGS) {
        overflow = 1;
        return;
    }
    if (ncol == cap) {
        cap = cap ? 2 * cap : 1024;
        store = realloc(store, (size_t)cap * m);
        if (!store) die("out of memory");
    }
    for (int k = 0; k < m; k++) store[ncol * m + k] = (unsigned char)col[k];
    ncol++;
}

static const int PERM3[6][3] = {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};

static void rec(int i)
{
    if (overflow) return;
    if (i == n) { record(); return; }
    int v = order[i];
    if (deg[v] == 1) { rec(i + 1); return; }
    int unc[3], nu = 0;
    for (int j = 0; j < 3; j++) if (col[inc[v][j]] < 0) unc[nu++] = inc[v][j];
    if (nu == 0) { rec(i + 1); return; }
    int miss[3], nm = 0;
    for (int c = 0; c < 3; c++) if (!((used[v] >> c) & 1)) miss[nm++] = c;
    if (nm != nu) return;
    int np = nu == 1 ? 1 : (nu == 2 ? 2 : 6);
    for (int p = 0; p < np; p++) {
        int assign[3];
        if (nu == 1) assign[0] = miss[0];
        else if (nu == 2) { assign[0] = miss[p]; assign[1] = miss[1 - p]; }
        else for (int j = 0; j < 3; j++) assign[j] = miss[PERM3[p][j]];
        int done = 0, ok = 1;
        for (int j = 0; j < nu; j++) {
            int k = unc[j], c = assign[j];
            int w = eu[k] == v ? ev[k] : eu[k];
            if ((used[w] >> c) & 1) { ok = 0; break; }
            col[k] = (signed char)c;
            used[eu[k]] |= (unsigned char)(1 << c);
            used[ev[k]] |= (unsigned char)(1 << c);
            done++;
        }
        if (ok) rec(i + 1);
        for (int j = done - 1; j >= 0; j--) {
            int k = unc[j], c = assign[j];
            col[k] = -1;
            used[eu[k]] &= (unsigned char)~(1 << c);
            used[ev[k]] &= (unsigned char)~(1 << c);
        }
    }
}

/* ---------------------------------------------------------------- hashing */
static long *table;
static long tsize;

static uint64_t hash_row(const unsigned char *r)
{
    uint64_t h = 1469598103934665603ULL;
    for (int k = 0; k < m; k++) { h ^= r[k]; h *= 1099511628211ULL; }
    return h;
}

static void build_table(void)
{
    tsize = 1;
    while (tsize < 2 * ncol + 2) tsize <<= 1;
    table = malloc(sizeof(long) * tsize);
    if (!table) die("out of memory");
    for (long i = 0; i < tsize; i++) table[i] = -1;
    for (long i = 0; i < ncol; i++) {
        uint64_t h = hash_row(store + i * m) & (tsize - 1);
        while (table[h] >= 0) h = (h + 1) & (tsize - 1);
        table[h] = i;
    }
}

static long lookup(const unsigned char *r)
{
    uint64_t h = hash_row(r) & (tsize - 1);
    while (table[h] >= 0) {
        if (memcmp(store + table[h] * m, r, m) == 0) return table[h];
        h = (h + 1) & (tsize - 1);
    }
    return -1;
}

/* ------------------------------------------------------------ union-find */
static long *parent;

static long find(long i)
{
    while (parent[i] != i) { parent[i] = parent[parent[i]]; i = parent[i]; }
    return i;
}

/* --------------------------------------------------------- Kempe cycles */
static int trace_cycle(const unsigned char *c, int k, int a, int b, int *buf)
{
    int len = 0;
    buf[len++] = k;
    int w = ev[k];
    int need = a + b - c[k];
    for (;;) {
        int nxt = -1;
        for (int j = 0; j < 3; j++) {
            int e = inc[w][j];
            if (c[e] == need) { nxt = e; break; }
        }
        if (nxt < 0) die("not a Tait colouring");
        if (nxt == k) break;
        buf[len++] = nxt;
        w = eu[nxt] == w ? ev[nxt] : eu[nxt];
        need = a + b - need;
    }
    return len;
}

static int other_end(int e, int w) { return eu[e] == w ? ev[e] : eu[e]; }

/* Edges of the (a,b)-component through edge k: a cycle, or a path whose ends
   are free vertices of degree one.  */
static int trace_component(const unsigned char *c, int k, int a, int b, int *buf)
{
    int len = 0;
    buf[len++] = k;
    for (int dir = 0; dir < 2; dir++) {
        int cur = k;
        int w = dir == 0 ? ev[k] : eu[k];
        int need = a + b - c[k];
        for (;;) {
            if (deg[w] == 1) break;
            int nxt = -1;
            for (int j = 0; j < 3; j++) {
                int e = inc[w][j];
                if (e != cur && c[e] == need) { nxt = e; break; }
            }
            if (nxt < 0) die("not a Tait colouring");
            if (nxt == k) return len;      /* closed: a cycle */
            buf[len++] = nxt;
            cur = nxt;
            w = other_end(nxt, w);
            need = a + b - need;
        }
    }
    return len;
}

static void ring_word(const unsigned char *c, char *out)
{
    int map[3] = {-1, -1, -1}, next = 0;
    for (int i = 0; i < rlen; i++) {
        int x = c[ring[i]];
        if (map[x] < 0) map[x] = next++;
        out[i] = (char)('0' + map[x]);
    }
    out[rlen] = 0;
}

static void normalize(unsigned char *r)
{
    int perm[3];
    for (int j = 0; j < 3; j++) perm[r[inc[0][j]]] = j;
    for (int k = 0; k < m; k++) r[k] = (unsigned char)perm[r[k]];
}

static int pair_good(const unsigned char *c, int x, int y, int *buf)
{
    if (y < 0) return 1;
    if (c[x] != c[y]) {
        int len = trace_cycle(c, x, c[x], c[y], buf);
        for (int i = 0; i < len; i++) if (buf[i] == y) return 1;
        return 0;
    }
    for (int beta = 0; beta < 3; beta++) {
        if (beta == c[x]) continue;
        int len = trace_cycle(c, x, c[x], beta, buf);
        for (int i = 0; i < len; i++) if (buf[i] == y) return 1;
    }
    return 0;
}

static const int PAIRS[3][2] = {{0, 1}, {0, 2}, {1, 2}};

static int process(void)
{
    if (scanf("%d %d %d", &n, &m, &t) != 3) return 0;
    eu = malloc(sizeof(int) * m);
    ev = malloc(sizeof(int) * m);
    inc = malloc(sizeof(int[3]) * n);
    deg = calloc(n, sizeof(int));
    for (int k = 0; k < m; k++) {
        if (scanf("%d %d", &eu[k], &ev[k]) != 2) die("bad edge line");
        if (eu[k] == ev[k]) die("loop");
        if (deg[eu[k]] >= 3 || deg[ev[k]] >= 3) die("vertex of degree above three");
        inc[eu[k]][deg[eu[k]]++] = k;
        inc[ev[k]][deg[ev[k]]++] = k;
    }
    ring_mode = t < 0;
    rlen = ring_mode ? -t : 0;
    if (ring_mode) t = 0;
    ring = malloc(sizeof(int) * (rlen > 0 ? rlen : 1));
    for (int i = 0; i < rlen; i++) if (scanf("%d", &ring[i]) != 1) die("bad ring line");
    for (int v = 0; v < n; v++) {
        if (deg[v] == 3) continue;
        if (!(ring_mode && deg[v] == 1)) die("vertex of degree below three");
    }
    if (deg[0] != 3) die("vertex 0 must have degree three");
    px = malloc(sizeof(int) * (t > 0 ? t : 1));
    py = malloc(sizeof(int) * (t > 0 ? t : 1));
    for (int i = 0; i < t; i++) if (scanf("%d %d", &px[i], &py[i]) != 2) die("bad pair line");

    /* vertex order: breadth first from 0 */
    order = malloc(sizeof(int) * n);
    char *seen = calloc(n, 1);
    int head = 0, tl = 0;
    order[tl++] = 0;
    seen[0] = 1;
    while (head < tl) {
        int v = order[head++];
        for (int j = 0; j < 3; j++) {
            int k = inc[v][j];
            int w = eu[k] == v ? ev[k] : eu[k];
            if (!seen[w]) { seen[w] = 1; order[tl++] = w; }
        }
    }
    if (tl != n) die("graph is not connected");

    col = malloc(m);
    used = calloc(n, 1);
    for (int k = 0; k < m; k++) col[k] = -1;
    ncol = 0;
    overflow = 0;
    int ok0 = 1;
    for (int j = 0; j < 3; j++) {
        int k = inc[0][j];
        int w = eu[k] == 0 ? ev[k] : eu[k];
        if ((used[w] >> j) & 1) ok0 = 0;
        col[k] = (signed char)j;
        used[eu[k]] |= (unsigned char)(1 << j);
        used[ev[k]] |= (unsigned char)(1 << j);
    }
    if (ok0) rec(1);
    if (overflow) {
        printf("OVERFLOW %ld\n", ncol);
        fflush(stdout);
    } else {
        build_table();
        parent = malloc(sizeof(long) * (ncol > 0 ? ncol : 1));
        for (long i = 0; i < ncol; i++) parent[i] = i;
        int *buf = malloc(sizeof(int) * (m + 1));
        int *cyc_id = malloc(sizeof(int) * m);
        int *start = malloc(sizeof(int) * (m + 1));
        int *edges = malloc(sizeof(int) * (m + 1));
        unsigned char *tmp = malloc(m);
        for (long i = 0; i < ncol; i++) {
            const unsigned char *r = store + i * m;
            for (int p = 0; p < 3; p++) {
                int a = PAIRS[p][0], b = PAIRS[p][1];
                for (int k = 0; k < m; k++) cyc_id[k] = -1;
                int ncyc = 0, pos = 0;
                for (int k = 0; k < m; k++) {
                    if ((r[k] == a || r[k] == b) && cyc_id[k] < 0) {
                        int len = trace_component(r, k, a, b, buf);
                        start[ncyc] = pos;
                        for (int q = 0; q < len; q++) { cyc_id[buf[q]] = ncyc; edges[pos++] = buf[q]; }
                        ncyc++;
                    }
                }
                start[ncyc] = pos;
                if (ncyc < 2) continue;
                for (int cy = 0; cy < ncyc; cy++) {
                    memcpy(tmp, r, m);
                    for (int q = start[cy]; q < start[cy + 1]; q++) {
                        int e = edges[q];
                        tmp[e] = (unsigned char)(a + b - tmp[e]);
                    }
                    normalize(tmp);
                    long j = lookup(tmp);
                    if (j < 0) die("switched colouring not found");
                    long ri = find(i), rj = find(j);
                    if (ri != rj) parent[ri] = rj;
                }
            }
        }
        /* classes */
        long *cls = malloc(sizeof(long) * (ncol > 0 ? ncol : 1));
        long nclass = 0;
        long *root_class = malloc(sizeof(long) * (ncol > 0 ? ncol : 1));
        for (long i = 0; i < ncol; i++) root_class[i] = -1;
        for (long i = 0; i < ncol; i++) {
            long r0 = find(i);
            if (root_class[r0] < 0) root_class[r0] = nclass++;
            cls[i] = root_class[r0];
        }
        long *size = calloc(nclass > 0 ? nclass : 1, sizeof(long));
        long *good = calloc((nclass > 0 ? nclass : 1) * (t > 0 ? t : 1), sizeof(long));
        for (long i = 0; i < ncol; i++) {
            size[cls[i]]++;
            for (int q = 0; q < t; q++)
                good[cls[i] * t + q] += pair_good(store + i * m, px[q], py[q], buf);
        }
        printf("%ld %ld\n", ncol, nclass);
        if (ring_mode) {
            /* collect the distinct ring words of every class */
            char *words = malloc((size_t)(ncol > 0 ? ncol : 1) * (rlen + 1));
            long *ord = malloc(sizeof(long) * (ncol > 0 ? ncol : 1));
            for (long i = 0; i < ncol; i++) ring_word(store + i * m, words + i * (rlen + 1));
            for (long c = 0; c < nclass; c++) {
                long cnt = 0;
                for (long i = 0; i < ncol; i++) if (cls[i] == c) ord[cnt++] = i;
                /* distinct words, quadratic but classes of ring words are tiny */
                long nw = 0;
                char **uniq = malloc(sizeof(char *) * (cnt > 0 ? cnt : 1));
                for (long q = 0; q < cnt; q++) {
                    char *w = words + ord[q] * (rlen + 1);
                    int dup = 0;
                    for (long z = 0; z < nw; z++) if (strcmp(uniq[z], w) == 0) { dup = 1; break; }
                    if (!dup) uniq[nw++] = w;
                }
                printf("%ld %ld", size[c], nw);
                for (long z = 0; z < nw; z++) printf(" %s", uniq[z]);
                printf("\n");
                free(uniq);
            }
            free(words); free(ord);
        } else {
            for (long c = 0; c < nclass; c++) {
                printf("%ld", size[c]);
                for (int q = 0; q < t; q++) printf(" %ld", good[c * t + q]);
                printf("\n");
            }
        }
        fflush(stdout);
        free(cls); free(root_class); free(size); free(good);
        free(buf); free(cyc_id); free(start); free(edges); free(tmp);
        free(parent); free(table);
    }
    free(eu); free(ev); free(inc); free(deg); free(px); free(py); free(ring);
    free(order); free(seen); free(col); free(used);
    return 1;
}

int main(void)
{
    while (process()) { }
    free(store);
    return 0;
}
