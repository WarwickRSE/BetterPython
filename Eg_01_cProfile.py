# What is profiling?
# Profiling means collecting metrics that measure the performance of a program during its execution.
# The simplest types of profilers measure the time taken by each function or line of code to execute and 
# the number of times each function/line is called (hot-path or hotspot profiling).
# This information can be used to identify performance bottlenecks in a program.
# NOTE: Running a profiler on a program may slow it down significantly.

# We will focus on function-level hot-path profiling with cProfile, but there are other perfomance metrics that may be of interest,
# such as memory usage or low-level hardware performance.
# This kind of information can be collected using more advanced profilers not covered here.
# For some other profilers that can be used with Python, see https://sig-rpc.github.io/profilers/python/


# cProfile


from SecretCode.dummy_program import run_simulations


if __name__ == "__main__":
    import cProfile
    import pstats

    profiler = cProfile.Profile()
    profiler.enable()

    # Run the simulation
    run_simulations()

    profiler.disable()
    profiler.dump_stats("simulation_profile.pstats")
    stats = pstats.Stats(profiler).sort_stats('cumtime')
    stats.print_stats(20)

    # Visualising the profiling results
    # The profiling results can be visualised using the snakeviz package.
    # To do this, install snakeviz with `pip install snakeviz` and then run:
    # `snakeviz simulation_profile.prof`

