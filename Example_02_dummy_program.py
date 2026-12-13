import cProfile
import pstats
from SupplementaryCode.dummy_program import run_simulations

#ENTRY POINT
if __name__ == "__main__":
    # Let's profile another piece of code.
    # The code can be found in SupplementaryCode/dummy_program.py. If you look
    # at the code,
    # beware that it is NOT a well-written code. We will get back to that
    # later.
    # At least the call graph and icicle plots 
    # will look a lot more interesting than for the previous example.

    # For more fine-grained profiling, we can use the cProfile module to
    # profile specific functions or blocks of code within a program.
    # profiler.enable() and profiler.disable() can be used to start and stop
    # profiling, respectively.
    profiler = cProfile.Profile()
    profiler.enable()

    # Run the simulation
    run_simulations()

    profiler.disable()
    profiler.dump_stats("simulation_profile.pstats")
    stats = pstats.Stats(profiler).sort_stats('cumtime')
    stats.print_stats(20)

    # Now generate the call graph and icicle plot for this code. The commands
    # are the same as before.
    # The term 'icicle plot' may make a little bit more sense if you look at
    # the snakeviz output.
    # Can you identify a few bottlenecks in the code?
    # We will get back to those later once we have learned a few tricks to
    # improve the performance of the code.

