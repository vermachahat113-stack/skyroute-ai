import numpy as np
import matplotlib.pyplot as plt

grid_size = (20,20,10) # x,y,z

# Obstacles
grid = np.zeros(grid_size)
grid[5:7,5:10,0:5]= 1
grid[4,4,0:3]=1

fig= plt.figure(figsize=(20,20))
ax = fig.add_subplot(111,projection='3d')

ax.voxels(grid,facecolors='gray',edgecolors='k')

ax.set_xlabel('X')
ax.set_xlabel('Y')
ax.set_xlabel('Z')
ax.set_title('3D Occupancy Grid Map')

plt.show()