#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.5.FLU')

cleanAllMeshInformation()

Point[ALL].assignMeshPoint(meshPoint=MeshPoint['MEDIUM'])

meshLines()

meshFaces()

deleteMesh()

Point[62,44,43,32,31,22,1,10,214,196,195,177,176,158,157,139,138,120,119,101,100,82,81,63,64,65,66,79,80,45,46,47,60,61,33,34,35,30,29,23,18,2,4,20,21,215,216,229,230,197,198,199,212,213,178,180,179,193,194,159,160,161,174,175,140,141,142,156,155,121,122,123,102,137,136,103,104,117,118,83,84,85,98,99].mesh=MeshPoint['STATOR_IRON_MEDIUM']


PointInfiniteBox[314,318,313,317,312,316,319,315].mesh=MeshPoint['INFINITE']


saveProject()

meshLines()

meshFaces()

deleteMesh()

Point[257,250,244,241,281,277,273,269,265,261].mesh=MeshPoint['AIR']


meshLines()

meshFaces()

saveProject()

deleteMesh()

meshLines()

PointCoordinates[320].delete()
saveProject()

Point[114,113,112,326,234,89,88,90,111,91,306,95,94,93,92,233,325,97,96,86,87,70,69,67,68,71,72,73,74,75,76,77,78,232,324,53,52,51,50,49,54,55,56,338,58,48,59,323,231,41,40,38,39,37,36,27,28,26,7,6,42,24,321,3,5,11,334,13,14,15,16,8,9,19,17,25,303,302,304,305,105,106,107,108,109,110,307,235,327,133,135,134,132,131,130,126,124,125,127,128,129,236,328,152,151,150,149,308,148,147,146,145,144,143,329,237,168,169,171,170,309,167,166,165,164,163,162,330,238,189,190,188,187,191,192,181,182,351,184,185,310,239,186,331,206,207,208,209,210,211,201,200,202,203,204,311,205,240,332,223,224,225,226,227,228,217,218,219,220,221,222,322,116,115,154,153,173,172].mesh=MeshPoint['AIR_GAP']


Point[291,262,260,259,288,289,258,256,255,286,254,287,251,252,284,253,242,285,245,247,246,248,243,283,300,282,301,280,279,298,278,299,275,276,296,297,274,272,271,294,295,268,270,267,292,293,290,263,264,266].mesh=MeshPoint['MAGNET']


PointCoordinates[249].delete()
saveProject()

meshLines()

deleteMesh()

meshFaces()

deleteMesh()

FaceAutomatic[73,76,79,82,85,88,91,93,67,71].meshGenerator=MeshGenerator['MAPPED']


meshLines()

meshFaces()

saveProject()

saveProject()

checkMesh()

saveProjectAs('MSAP_v2.6.FLU')

meshFaces()

displayArrowsOnMagnet()

Face[68].region=RegionFace['AIR']


displayArrowsOnMagnet()

deleteArrows()

saveProject()

Scenario['REFERENCEVALUES'].solve(projectName='MSAP_v2.6.FLU')

displayIsovalues()

saveProjectAs('MSAP_v2.7.FLU')

displayIsovalues()

displayIsolines()

lastInstance = SensorPredefinedMagForce(name='Force',
                         support=ComputationSupportFaceRegion(region=[RegionFace['MAGNET_1'],
                                                                      RegionFace['MAGNET_2'],
                                                                      RegionFace['MAGNET_3'],
                                                                      RegionFace['MAGNET_4'],
                                                                      RegionFace['MAGNET_5'],
                                                                      RegionFace['MAGNET_6'],
                                                                      RegionFace['MAGNET_7'],
                                                                      RegionFace['MAGNET_8'],
                                                                      RegionFace['MAGNET_9'],
                                                                      RegionFace['MAGNET_10'],
                                                                      RegionFace['STATOR_IRON']]))

Scenario['REFERENCEVALUES'].deleteAllResults()

Scenario['REFERENCEVALUES'].solve(projectName='MSAP_v2.7.FLU')

saveProject()

evaluateSensors()

predefine['FORCE'].delete()
saveProject()

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['REFERENCEVALUES'].solve(projectName='MSAP_v2.7.FLU')

Scenario['REFERENCEVALUES'].deleteAllResults()

closeProject()

exit()
