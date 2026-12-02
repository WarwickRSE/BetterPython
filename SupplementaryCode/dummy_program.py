# This code does not do anything useful, but it is used to demonstrate usage of the cProfile module to profile a Python program.
# (It essentially spends a lot of time doing nothing at all but in a mildly interesting structure.)

from time import sleep
import numpy as np
import cProfile
import pstats

class Material:
    def __init__(self, name, data):
        self.name = name
        self.data = data

    def get_properties(self):
        print("Getting properties for material {}".format(self.name))
        sleep(0.03)
        return "properties of {}".format(self.name)

class Geometry:
    def __init__(self, name, data):
        self.name = name
        self.data = data

    def get_geometry(self):
        print("Getting geometry for {}".format(self.name))
        coords = np.random.rand(1000, 3)  # Simulate some geometry data
        sleep(0.027)
        return "geometry of {}".format(self.name)

class Solver:
    def __init__(self, input_data):
        self.input_data = input_data

    def initialise_solver(self):
        print("Initialising solver")
        sleep(0.3)

    def solve(self):
        print("Solving problem")
        a = 0
        b = 5
        for i in range(1000000):
            a += i
            b -= i
        sleep(0.5)

class Simulator:
    def __init__(self, input_data):
        self.input_data = input_data
        

    def initialise_simulation(self):
        print("Initialising simulation")
        self.geometry = Geometry("my_geometry", self.input_data)
        self.material = Material("my_material", self.input_data)
        sleep(0.3)

    def solver_input(self, step):
        Material_properties = self.material.get_properties()
        Geometry_data = self.geometry.get_geometry()
        return Material_properties + " and " + Geometry_data + " for step {}".format(step)

    def postprocess(self):
        print("Postprocessing results")
        sleep(0.3)
    
    def run(self):
        self.initialise_simulation()
        for step in range(3):
            sol = Solver(self.solver_input(step))
            sol.initialise_solver()
            sol.solve()
        self.postprocess()

    def results(self):
        return "simulation results"

def read_data(file):
    print("Reading data from {}".format(file))
    sleep(0.3)
    return "input data from {}".format(file)

def write_results(results, output_path):
    print("Writing results to {}".format(output_path))
    sleep(0.3)
    print("Results written to {}".format(output_path))

def simulation(input_files, output_path):
    for file in input_files:
        input_data = read_data(file)
        my_simulator = Simulator(input_data)  
        my_simulator.run()
        results = my_simulator.results()
        write_results(results, output_path)


def run_simulations():
    input_files = ["input_file_1.txt", "input_file_2.txt", "input_file_3.txt"]
    output_path = "output_results.txt"
    simulation(input_files, output_path)
