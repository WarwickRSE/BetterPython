
# cProfile


from SupplementaryCode.dummy_program import run_simulations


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

