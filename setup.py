from glob import glob
import os
import sys
from setuptools import setup

if sys.version_info[:2] < (3, 7):
    error = (
        "graphsync 3.4+ requires Python 3.7 or later (%d.%d detected). \n"
    )
    sys.stderr.write(error + "\n")
    sys.exit(1)


name = "graphsync"
description = "Python package for creating and manipulating graphs and networks"
authors = {
    "Hagberg": ("Milton Kaufman", "miltonkaufman@proton.me"),
}
maintainer = "graphsync Developers"
maintainer_email = "graphsync-discuss@googlegroups.com"
url = "https://networkx.org/"
project_urls = {
    "Bug Tracker": "https://github.com/miltonkaufman/graphsync/issues",
    "Documentation": "https://networkx.org/documentation/stable/",
    "Source Code": "https://github.com/miltonkaufman/graphsync",
}
platforms = ["Linux", "Mac OSX", "Windows", "Unix"]
keywords = [
    "Networks",
    "Graph Theory",
    "Mathematics",
    "network",
    "graph",
    "discrete mathematics",
    "math",
]
classifiers = [
    "Development Status :: 5 - Production/Stable",
    "Intended Audience :: Developers",
    "Intended Audience :: Science/Research",
    "License :: OSI Approved :: BSD License",
    "Operating System :: OS Independent",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.7",
    "Programming Language :: Python :: 3.8",
    "Programming Language :: Python :: 3.9",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "Programming Language :: Python :: 3.13",
    "Programming Language :: Python :: 3 :: Only",
    "Topic :: Software Development :: Libraries :: Python Modules",
    "Topic :: Scientific/Engineering :: Bio-Informatics",
    "Topic :: Scientific/Engineering :: Information Analysis",
    "Topic :: Scientific/Engineering :: Mathematics",
    "Topic :: Scientific/Engineering :: Physics",
]

with open("graphsync/__init__.py") as fid:
    for line in fid:
        if line.startswith("__version__"):
            version = line.strip().split()[-1][1:-1]
            break

packages = [
    "graphsync",
    "graphsync.algorithms",
    "graphsync.algorithms.assortativity",
    "graphsync.algorithms.bipartite",
    "graphsync.algorithms.node_classification",
    "graphsync.algorithms.centrality",
    "graphsync.algorithms.community",
    "graphsync.algorithms.components",
    "graphsync.algorithms.connectivity",
    "graphsync.algorithms.coloring",
    "graphsync.algorithms.flow",
    "graphsync.algorithms.minors",
    "graphsync.algorithms.traversal",
    "graphsync.algorithms.isomorphism",
    "graphsync.algorithms.shortest_paths",
    "graphsync.algorithms.link_analysis",
    "graphsync.algorithms.operators",
    "graphsync.algorithms.approximation",
    "graphsync.algorithms.tree",
    "graphsync.classes",
    "graphsync.generators",
    "graphsync.drawing",
    "graphsync.linalg",
    "graphsync.readwrite",
    "graphsync.readwrite.json_graph",
    "graphsync.tests",
    "graphsync.testing",
    "graphsync.utils",
]

docdirbase = "share/doc/graphsync-%s" % version
# add basic documentation
data = [(docdirbase, glob("*.txt"))]
# add examples
for d in [
    ".",
    "advanced",
    "algorithms",
    "basic",
    "3d_drawing",
    "drawing",
    "graph",
    "javascript",
    "jit",
    "pygraphviz",
    "subclass",
]:
    dd = os.path.join(docdirbase, "examples", d)
    pp = os.path.join("examples", d)
    data.append((dd, glob(os.path.join(pp, "*.txt"))))
    data.append((dd, glob(os.path.join(pp, "*.py"))))
    data.append((dd, glob(os.path.join(pp, "*.bz2"))))
    data.append((dd, glob(os.path.join(pp, "*.gz"))))
    data.append((dd, glob(os.path.join(pp, "*.mbox"))))
    data.append((dd, glob(os.path.join(pp, "*.edgelist"))))
# add js force examples
dd = os.path.join(docdirbase, "examples", "javascript/force")
pp = os.path.join("examples", "javascript/force")
data.append((dd, glob(os.path.join(pp, "*"))))

# add the tests
package_data = {
    "graphsync": ["tests/*.py"],
    "graphsync.algorithms": ["tests/*.py"],
    "graphsync.algorithms.assortativity": ["tests/*.py"],
    "graphsync.algorithms.bipartite": ["tests/*.py"],
    "graphsync.algorithms.node_classification": ["tests/*.py"],
    "graphsync.algorithms.centrality": ["tests/*.py"],
    "graphsync.algorithms.community": ["tests/*.py"],
    "graphsync.algorithms.components": ["tests/*.py"],
    "graphsync.algorithms.connectivity": ["tests/*.py"],
    "graphsync.algorithms.coloring": ["tests/*.py"],
    "graphsync.algorithms.minors": ["tests/*.py"],
    "graphsync.algorithms.flow": ["tests/*.py", "tests/*.bz2"],
    "graphsync.algorithms.isomorphism": ["tests/*.py", "tests/*.*99"],
    "graphsync.algorithms.link_analysis": ["tests/*.py"],
    "graphsync.algorithms.approximation": ["tests/*.py"],
    "graphsync.algorithms.operators": ["tests/*.py"],
    "graphsync.algorithms.shortest_paths": ["tests/*.py"],
    "graphsync.algorithms.traversal": ["tests/*.py"],
    "graphsync.algorithms.tree": ["tests/*.py"],
    "graphsync.classes": ["tests/*.py"],
    "graphsync.generators": ["tests/*.py", "atlas.dat.gz"],
    "graphsync.drawing": ["tests/*.py"],
    "graphsync.linalg": ["tests/*.py"],
    "graphsync.readwrite": ["tests/*.py"],
    "graphsync.readwrite.json_graph": ["tests/*.py"],
    "graphsync.testing": ["tests/*.py"],
    "graphsync.utils": ["tests/*.py", "*.pem"],
}


def parse_requirements_file(filename):
    with open(filename) as fid:
        requires = [l.strip() for l in fid.readlines() if not l.startswith("#")]

    return requires


install_requires = []
extras_require = {
    dep: parse_requirements_file("requirements/" + dep + ".txt")
    for dep in ["default", "developer", "doc", "extra", "test"]
}

with open("README.rst", "r") as fh:
    long_description = fh.read()

if __name__ == "__main__":

    setup(
        name=name,
        version=version,
        maintainer=maintainer,
        maintainer_email=maintainer_email,
        author=authors["Hagberg"][0],
        author_email=authors["Hagberg"][1],
        description=description,
        keywords=keywords,
        long_description=long_description,
        platforms=platforms,
        url=url,
        project_urls=project_urls,
        classifiers=classifiers,
        packages=packages,
        data_files=data,
        package_data=package_data,
        install_requires=install_requires,
        extras_require=extras_require,
        python_requires=">=3.7",
        zip_safe=False,
    )
