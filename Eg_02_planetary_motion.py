import cProfile
import pstats
from SecretCode import planets


if __name__ == "__main__":

    # Let's start by running the demo code.
    # The code contains some simple timers to show how long the simulation and plotting takes.
    planets.demo()

    # Plotting takes up a significant proportion of the time. So the profiler output for the 'demo' function
    # would likely show many calls to matplotlib functions.  

    cProfile.run('planets.run()', 'profile_planets.pstats')

    # Load the profile data
    stats = pstats.Stats('profile_planets.pstats')
    stats.sort_stats('cumulative')
    stats.print_stats(10)  # Print the top 10 functions by cumulative time


    
