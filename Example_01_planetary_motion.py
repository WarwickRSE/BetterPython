import cProfile
import pstats
from SupplementaryCode import planets

#ENTRY POINT
if __name__ == "__main__":

    # What is profiling?
    # Profiling means collecting metrics that measure the performance of a
    # program during its execution.
    # The simplest types of profilers measure the time taken by each function
    # or line of code to execute and
    # the number of times each function/line is called (hot-path or hotspot
    # profiling).
    # This information can be used to identify performance bottlenecks in a
    # program.
    # NOTE: Running a profiler on a program may slow it down significantly.

    # We will focus on function-level hot-path profiling with cProfile, but
    # there are other performance metrics that may be of interest,
    # such as line-level timings, memory usage or low-level hardware
    # performance.
    # This kind of information can be collected using more advanced profilers
    # not covered here.
    # For some other profilers that can be used with Python, see
    # https://sig-rpc.github.io/profilers/python/

    # cProfile is part of the Python standard library.
    # It is a command-line tool that can be used to profile a Python program
    # and generate a report of the profiling results.
    # It can also be used as a module to profile a specific function or block
    # of code within a program.

    # We will look at an example code that calculates the orbits of the
    # planets in our solar system around the sun.
    # (As an N body gravitational system)
    # Pluto has been re-promoted to a planet for the purpose of this
    # simulation.
    # Let's run the demo code that plots the orbits of the planets.
    planets.demo()

    # Plotting takes up a significant proportion of the time. So the profiler
    # output for the 'demo' function
    # would likely show many calls to matplotlib functions. The code has a
    # 'run' function that only runs the
    # simulation without plotting. We will profile this function instead.

    cProfile.run('planets.run()', 'profile_planets.pstats')

    # Load the profile data and print the top 10 functions by cumulative time.
    stats = pstats.Stats('profile_planets.pstats')
    stats.sort_stats('cumulative')
    stats.print_stats(10)  # Print the top 10 functions by cumulative time

    # What the columns mean:
    # ncalls: number of calls to the function
    # tottime: total time spent in the function (excluding time made in calls
    # to sub-functions)
    # percall: tottime/ncalls
    # cumtime: cumulative time spent in this and all subfunctions (from
    # invocation till exit)
    # percall: cumtime/ncalls 
    # The last column shows the function name and location.
    # Curly braces indicate that the function is a built-in function or method
    # that is implemented
    # in a compiled language. No information about the line number is
    # available.

    # In which functions is the most time spent?

    # Visualisation with gprof2dot
    # The profiling results can be visualised using the gprof2dot package.
    # gprof2dot is a command-line tool for generating call graphs from
    # profiling data.
    # Call graphs show which functions call which other functions and how much
    # time is spent in each function.
    # To generate a call graph, install gprof2dot with `pip install gprof2dot`
    # and then run:
    # `gprof2dot -f pstats profile_planets.pstats -o profile_planets.dot`
    # This generates a dot file, which is a standardised way of representing
    # graphs
    # The call graph can be rendered as a PNG image using the Graphviz
    # package.
    # To do this, install Graphviz (see https://graphviz.org/download/), for
    # example,
    # `sudo apt install graphviz` (Ubuntu) or `brew install graphviz` (MacOS)
    # and then run:
    # `dot -Tpng profile_planets.dot -o profile_planets.png`

    # To skip saving the dot file, you can run the following command instead:
    # `gprof2dot -f pstats profile_planets.pstats | dot -Tpng -o
    # profile_planets.png`

    # The colours in the call graph are indicative of the time spent in each
    # function and the
    # thickness of the arrows shows how the time is distributed between the
    # functions that are called.

    # Now take a look at the SupplementaryCode/planets.py file and compare the
    # code to the call graph.
    # Can you see how they relate to each other?

    # Visualisation with snakeviz
    # The profiling results can be visualised using the snakeviz package.
    # To do this, install snakeviz with `pip install snakeviz` and then run:
    # `snakeviz profile_planets.pstats`
    # The output should open in a web browser.
    # This type of visualisations is called an icicle plot. The width of each
    # rectangle represents the time spent in that function.
    # The next level down in the plot shows the functions called by that
    # function, and so on.
    # If instead, the root function is at the bottom of the plot, it is called
    # a flame graph.
    # This is a popular version used by many profilers, for example the Matlab
    # Profiler.

    
