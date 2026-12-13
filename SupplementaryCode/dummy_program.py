# This code does not do anything useful, but it is used to demonstrate usage
# of the cProfile module to profile a Python program.
# (It performs a few rather useless calculations and spends some time doing
# nothing at all.)

from time import sleep
import numpy as np

def gaussian_kernel(size, sigma=1):
    """
    Generates a 2D Gaussian kernel.
    These are the weights that will be multiplied with the color values for 
    each pixel in a neighbourhood around a pixel when averaging the colors to 
    create the blurring effect.
    """
    ax = np.linspace(-(size // 2), size // 2, size)
    xx, yy = np.meshgrid(ax, ax)
    kernel = np.exp(-(xx**2 + yy**2) / (2. * sigma**2))
    return kernel / np.sum(kernel)

def convolve(image, kernel):
    """
    Applies a convolution operation to an image using a given kernel.
    This is the part where the colors of the pixels are averaged together to 
    create the blurring effect.
    """
    blurred_image = np.zeros((
        image.shape[0] - kernel.shape[0] + 1, 
        image.shape[1] - kernel.shape[1] + 1, 
        image.shape[2]))
    kernel_size = kernel.shape[0]
    for i in range(blurred_image.shape[0]):
        for j in range(blurred_image.shape[1]):
            region = image[i:i + kernel_size, j:j + kernel_size]
            blurred_image[i, j] = np.sum(
                region * kernel[:, :, np.newaxis], 
                axis=(0, 1)
            )
    return blurred_image

def blur_image(image, kernel_size=5, sigma=1):
    """Applies Gaussian blur to an image."""
    kernel = gaussian_kernel(kernel_size, sigma)

    # Pad the image to handle borders
    pad_width = kernel_size // 2
    padded_image = np.pad(
        image, 
        ((pad_width, pad_width), (pad_width, pad_width), (0, 0)),
          mode='reflect'
    )

    # Convolve the kernel over the image
    blurred_image = convolve(padded_image, kernel)
    blurred_image = np.clip(blurred_image, 0, 1)
    # Ensure pixel values are in the range [0, 1]

    return blurred_image

class Material:
    def __init__(self, name, data):
        self.name = name
        self.data = data
        self.params = np.random.rand(1000000)
        self.mat_a = np.random.rand(10000, 1000)

    def get_properties(self, param):
        if param in self.params:
            return self.mat_a
        else:
            mat_b = np.zeros((1000, 1000))
            for i in range(1000):
                for j in range(1000):
                    mat_b[i, j] = self.mat_a[i, j] * 2 + self.mat_a[i, j] ** 2
            return mat_b

class Geometry:
    def __init__(self, name, data):
        self.name = name
        self.data = data

    def get_geometry(self):
        coords = np.random.rand(1000, 3)  # Simulate some geometry data
        return coords

class Solver:
    def __init__(self, input_data):
        self.input_data = input_data

    def initialise_solver(self):
        sleep(0.05)

    def solve(self):
        Material_properties, Geometry_data = self.input_data
        # Simulate some computation using the input data
        result = np.zeros(
            (Material_properties.shape[0], Geometry_data.shape[1])
        )
        for i in range(Material_properties.shape[0]):
            for j in range(Geometry_data.shape[1]):
                for k in range(Material_properties.shape[1]):
                    result[i, j] += Material_properties[i, k] \
                        * Geometry_data[k, j]

        return result
class Simulator:
    def __init__(self, input_data):
        self.input_data = input_data
        self.image = np.random.rand(1000, 1000, 3)  # Simulate some image data
        

    def initialise_simulation(self):
        self.geometry = Geometry("my_geometry", self.input_data)
        self.material = Material("my_material", self.input_data)
        self.blurred_image = blur_image(self.image, kernel_size=5, sigma=1)

    def solver_input(self, step):
        Material_properties = self.material.get_properties(np.random.rand())
        Geometry_data = self.geometry.get_geometry() 
        return Material_properties, Geometry_data

    def postprocess(self):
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
    input_files = ["input_file_1.txt", "input_file_2.txt"]
    output_path = "output_results.txt"
    simulation(input_files, output_path)
