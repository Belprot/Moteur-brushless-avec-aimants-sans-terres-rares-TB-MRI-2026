#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['MAGNET_ANGLE'].expression='32.5'


InfiniteBoxDisc['InfiniteBoxDisc'].complete2D(buildingOption='Faces',
           coordSys=CoordSys['GEOM_CORRECT_1'],
           linkMesh='LinkMesh')

InfiniteBoxDisc['InfiniteBoxDisc'].complete2D(buildingOption='Faces',
           coordSys=CoordSys['GEOM_CORRECT_1'],
           linkMesh='LinkMesh')

result = checkGeometry()

checkMesh()

meshLines()

meshFaces()

checkMesh()

closeProject()

exit()
