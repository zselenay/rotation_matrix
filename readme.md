# 3D Rotation Matrix Visualizer (X, Y, Z Axes)

This project provides a simple Python implementation of the fundamental 3D rotation matrices ($\mathbf{R}_x, \mathbf{R}_y, \mathbf{R}_z$) and visualizes their effect on a 3D vector using Matplotlib.

## Key Features

* **Rotation Functions:** Dedicated functions (`rot_x`, `rot_y`, `rot_z`) to generate $3 \times 3$ rotation matrices for a given angle (in degrees).
* **Vector Transformation:** Applies the rotation matrix to an initial vector using NumPy's matrix multiplication.
* **3D Visualization:** Uses Matplotlib's `mpl_toolkits.mplot3d` to display the original vector and the rotated vector simultaneously, providing a clear visual representation of the transformation.

## Prerequisites

To run this code, you need Python and the following libraries:

* `numpy`
* `matplotlib` (including `mpl_toolkits.mplot3d`)

You can install them using pip:

```bash
pip install numpy matplotlib