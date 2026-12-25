# Maps Coloring Python

Python implementation of an experimental Four Color Theorem algorithm based
on Tait edge-coloring, graph reduction, and Kempe-chain color switching.

The homepage with the full story is
[4coloring.wordpress.com](https://4coloring.wordpress.com).

## Documentation

- [Algorithm](docs/algorithm.md)
- [Current architecture](docs/architecture.md)
- [Development guide](docs/development.md)

## Example

This graph was colored by the Python program:

<p>
  <a href="https://github.com/stefanutti/maps-coloring-python/blob/master/graphs_created_and_colored/Test-1996-Vertices-2994-Edges.png">
    <img src="https://github.com/stefanutti/maps-coloring-python/blob/master/graphs_created_and_colored/Test-1996-Vertices-2994-Edges-small.png" alt="Planar graph colored with three edge colors">
  </a>
</p>

It has 1,996 vertices and 2,994 edges. Starting from its planar
representation, the historical run took about ten seconds. See the
[algorithm write-up](https://4coloring.wordpress.com/2017/07/09/four-color-theorem-a-fast-algorithm-2/)
and download the
[DOT input](https://github.com/stefanutti/maps-coloring-python/blob/master/graphs_created_and_colored/Test-1996-Vertices-2994-Edges.dot).

## Credits

The S12 strategy uses 2558 reducible configurations by John P. Steinberger, from
[An unavoidable set of D-reducible configurations](https://arxiv.org/abs/0905.0043)
(2009). They are in
[`reducible_configurations_large.txt`](ct/reducible_configurations_large.txt).
The original file states no licence, and the licence of this repository does not
cover them.

The map with 87 faces in
[`s10-blocked-pentagon-87.planar`](ct/examples/planar/s10-blocked-pentagon-87.planar)
and its coloring in the tests are by Michael Amor Righi, from
[A planar triangulation in which Kempe changes cannot always free a vertex of degree five](https://doi.org/10.5281/zenodo.25365237)
(preprint, 2026). They are under the
[MIT licence](ct/examples/planar/s10-blocked-pentagon-87.LICENSE.txt).

## Videos

Videos of the Python and Java programs are available on the
[project YouTube channel](https://www.youtube.com/user/mariostefanutti/videos).
