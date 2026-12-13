import cProfile
import pstats
from SupplementaryCode.dummy_program_optimised import run_simulations

#ENTRY POINT
if __name__ == "__main__":
    # Let us revisit the dummy program we profiled in
    # Example_02_dummy_program.py.
    profiler = cProfile.Profile()
    profiler.enable()

    # Run the simulation
    run_simulations()

    profiler.disable()
    profiler.dump_stats("simulation_profile.pstats")
    stats = pstats.Stats(profiler).sort_stats('cumtime')
    stats.print_stats(20)

    # Again, generate the call graph and icicle plot for this code and
    # identify a few bottlenecks in the code.
    # The function run_simulation is imported from a copy of the code
    # in SupplementaryCode/dummy_program_optimised.py.
    # Can you use some of the tricks we have learned to improve the
    # performance of the code?
    # Open SupplementaryCode/dummy_program_optimised.py and make the necessary
    # changes.
    # After each change, run this code again and check the profiling results
    # to see if the performance has improved.

    # NOTE: The code itself really isn't very useful or meaningful, but even
    # without understanding the big picture,
    # it is often possible to improve performance.

    
