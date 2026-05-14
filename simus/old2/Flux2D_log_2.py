#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/aaa.FLU')

saveProjectAs('../MSAP_v1.0_A.FLU')

Point[242].color=Color['Pink_Dark']


MeshPoint['AIR_ENCOCHE'].value='0.9'


deleteMesh()

meshLines()

meshFaces()

MeshPoint['AIR_ENCOCHE'].value='1'


PointCoordinates[14,15].mesh=MeshPoint['AIR_ENCOCHE']


deleteMesh()

meshLines()

meshFaces()

deleteMesh()

PointCoordinates[14,15].mesh=MeshPoint['AIR_GAP']


meshLines()

meshFaces()

saveProject()

MeshPoint['ROTOR_IRON'].delete()
saveProject()

convertApplicationToMagneticTransient(projectName='../MSAP_v1.0_A_GEN_OP')

saveProject()

closeProject()

exit()
