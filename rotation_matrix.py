import numpy as np
import math
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
def rot_x(angle):
    """
    x ekseni etrafında dönme matrisi 
    angle:dönme açısı derece cinsinden
    return:3x3 numpy array
    """
    angle_radyan=math.radians(angle)
    cosx=math.cos(angle_radyan)
    sinx=math.sin(angle_radyan)
    rotation_x=np.array([[1,0,0],[0,cosx,-sinx],[0,sinx,cosx]])
    return rotation_x
def rot_y(angle):
    """
    y ekseni etrafında dönme matrisi 
    angle:dönme açısı derece cinsinden
    return:3x3 numpy array
    """
    angle_rad=math.radians(angle)
    cosx=math.cos(angle_rad)
    sinx=math.sin(angle_rad)
    rotation_y=np.array([[cosx,0,sinx],[0,1,0],[-sinx,0,cosx]])
    return rotation_y
def rot_z(angle):
    """
    z ekseni etrafında dönme matrisi 
    angle:dönme açısı derece cinsinden
    return:3x3 numpy array
    """
    angle_rad=math.radians(angle)
    cosx=math.cos(angle_rad)
    sinx=math.sin(angle_rad)
    rotation_z=np.array([[cosx,-sinx,0],[sinx,cosx,0],[0,0,1]])
    return rotation_z
def visualize_rotation(vector,rotation_matrix,angle,axis_name):
    rotated_vector=rotation_matrix@vector
    cizim_baslatma=plt.figure(figsize=(10,8))
    eksen_olusturma=cizim_baslatma.add_subplot(111,projection='3d')
    eksen_olusturma.quiver(0,0,0,vector[0],vector[1],vector[2],color='b',arrow_length_ratio=0.1,label='başlangıç vektörü')
    eksen_olusturma.quiver(0,0,0,rotated_vector[0],rotated_vector[1],rotated_vector[2],color='r',arrow_length_ratio=0.1,label='dönmüş vektör')
    max_coord=max(np.max(np.abs(vector)),np.max(np.abs(rotated_vector)))+1
    eksen_olusturma.set_xlim([-max_coord,max_coord])
    eksen_olusturma.set_ylim([-max_coord,max_coord])
    eksen_olusturma.set_zlim([-max_coord,max_coord])
    eksen_olusturma.set_xlabel('x ekseni')
    eksen_olusturma.set_ylabel('y ekseni')
    eksen_olusturma.set_zlabel('z ekseni')
    eksen_olusturma.set_title("eksen etrafında rotasyon")
    eksen_olusturma.legend()
    plt.show()
deneme_matris=np.array([[2],[1],[3]])
angle=45
rotate=rot_z(angle)
visualize_rotation(deneme_matris,rotate,angle,'X')