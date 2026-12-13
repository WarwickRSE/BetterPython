import matplotlib.pyplot as plt
import numpy as np
import cv2
from timeit import default_timer as timer
from skimage import data as skimage_data

def gaussian_kernel(size, sigma=1):
    """
    Generates a 2D Gaussian kernel.
    These are the weights that will be multiplied with the color values for 
    each pixel in a neighbourhood
    around a pixel when averaging the colors to create the blurring effect.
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
        image.shape[2]
    ))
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

#ENTRY POINT
if __name__ == "__main__":
    # One of the main reasons why Python is slower than languages like C/C++ 
    # or Fortran is that it is an interpreted language.
    # This means (in simplified terms) that Python code is read, translated 
    # into machine code and executed line by line at runtime. For compiled 
    # languages, the translation into machine code is a separate step so that 
    # execution can be much faster.
    # To combine the advantages of an interpreted language with the speed of 
    # compiled languages, we often use a hybrid approach where performance-
    # critical parts of the code are implemented in a compiled language and 
    # then called from Python.
    # This is the approach taken by many popular Python libraries such as NumPy, 
    # SciPy etc. Hence, if an optimised implementation of a function is available 
    # in a library, using it is often the easiest way to improve the performance 
    # of Python code.

    # In this example we will look at the performance of a custom
    # implementation of a Gaussian blur and
    # compare it to the performance of OpenCV's implementation.
    # We will then use scipy to improve the performance of our custom
    # implementation.

    # What is a Gaussian blur?
    # A common image processing technique that creates a blurring effect by
    # averaging the
    # pixels in a neighborhood around each pixel, with the weights of the
    # neighboring pixels determined
    # by a Gaussian function.

    image = skimage_data.chelsea()/255.0  # Load and normalize the image

    # Compare the performance of OpenCV's Gaussian blur with our custom
    # implementation
    start = timer()
    # Apply custom Gaussian blur
    blurred = blur_image(image, kernel_size=15, sigma=5)
    end = timer()
    print(f"Custom blur time: {end - start:.4f} seconds")

    start = timer()
    blurred_opencv = cv2.GaussianBlur(image, (15, 15), 5)  
    end = timer()
    print(f"OpenCV Gaussian blur time: {end - start:.4f} seconds")


    # Plot the original and blurred images side by side
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(18, 6))
    ax1.imshow(image)
    ax1.set_title('Original')
    ax1.axis('off')
    ax2.imshow(blurred)
    ax2.set_title('Blurred Custom')
    ax2.axis('off')
    ax3.imshow(blurred_opencv)
    ax3.set_title('Blurred OpenCV')
    ax3.axis('off')
    plt.show()

    # In this case, we are very lucky that a complete implementation of a
    # Gaussian blur is already available in OpenCV.
    # But what if we are implementing a new algorithm that is not available in
    # a library?
    # Looking at the code, can you guess which of the three functions is
    # likely to be the bottleneck?
    # You can use cProfile to point you in the right direction.
    # Once you've identified the bottleneck, scroll down to the bottom of the
    # file for a hint
    # on how to improve the performance of the custom implementation using a
    # library function.









































# Hopefully you have identified that the bottleneck is the convolution
# function
# (nested for-loops are often the culprit).
# Luckily, there is a function in the scipy library that implements the
# convolution operation.
# Add the following import statement to the top of the file:
# from scipy.signal import convolve as scipy_convolve
# Then replace the convolve function with the following line:
# blurred_image = scipy_convolve(padded_image, kernel[:, :, np.newaxis],
# mode='valid')
# Then re-run the program. How does the performance compare to the OpenCV
# implementation now?