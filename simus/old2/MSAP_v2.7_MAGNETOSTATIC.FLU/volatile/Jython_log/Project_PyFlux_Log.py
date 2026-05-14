#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v2\MSAP_v2.6.FLU\persistent\Jython_log\Project_PyFlux_Log_3.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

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

#! Sun May 10 20:20:29 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.7.FLU')

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['REFERENCEVALUES'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.7.FLU')

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsolines()

displayIsovalues()

saveProject()

#! Sun May 10 22:12:22 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.7.FLU')

#! Sun May 10 22:12:24 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.7.FLU')

saveProjectAs('MSAP_v2.7_MAGNETOSTATIC.FLU')

#! Sun May 10 22:18:29 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.7_MAGNETOSTATIC.FLU')

displayIsovalues()

cleanInvalidPaths()

PathArcCenterAngle(name='Path_1',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=720),
                   regionFace='MOBILE_AIR',
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['XY1'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='36')


cleanInvalidPaths()

PathArcCenterAngle(name='Path_1',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=50),
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['XY1'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='36')


lastInstance = CompoundPath(name='air_gap_path',
             paths=[Path['PATH_1']],
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

Path[2].setInvisible()

Path['PATH_1'].visibility=Visibility['VISIBLE']


PathArcCenterAngle(name='PATH_2',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=50),
                   regionFace='MOBILE_AIR',
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['XY1'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='36',
                   previousPath=Path['PATH_1'])


Path[2].setInvisible()

Path[3].setInvisible()

Path['PATH_1'].visibility=Visibility['VISIBLE']


CompoundPath['AIR_GAP_PATH'].paths=[Path['PATH_1']]


cleanInvalidPaths()

Path[2].setVisible()

Path[2].setVisible()

cleanInvalidPaths()

CompoundPath['AIR_GAP_PATH'].delete()
PathArcCenterAngle(name='Path_1',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=720),
                   regionFace='MOBILE_AIR',
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['XY1'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='36')


lastInstance = CompoundPath(name='AIR_GAP_PATH',
             paths=[Path['PATH_1']],
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

DeleteAllResults(deletePostprocessingResults='yes')

cleanInvalidPaths()

saveProject()

Scenario['REFERENCEVALUES'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.7_MAGNETOSTATIC.FLU')

SpatialCurve(name='SpatialCurve_1',
             compoundPath=CompoundPath['AIR_GAP_PATH'],
             formula=['B*N'])

displayIsovalues()

VariationParameter['CURRENT'].referenceValue=0.0


Scenario['REFERENCEVALUES'].deleteAllResults()

checkProject()

Scenario['REFERENCEVALUES'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.7_MAGNETOSTATIC.FLU')

displayIsovalues()

SpatialCurve(name='SpatialCurve_1',
             compoundPath=CompoundPath['AIR_GAP_PATH'],
             formula=['B*N'])

displayIsovalues()

displayIsolines()

displayIsolines()

displayIsovalues()

displayIsovalues()

displayIsolines()

DeleteAllResults(deletePostprocessingResults='yes')

Material['COGENT_M400_50A_50HZ'].usedByWithName()
lastInstance = Material(name='AIR',
         propertyBH=PropertyBhLinear(mur='1'))

Material['AIR'].delete()
Scenario['REFERENCEVALUES'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.7_MAGNETOSTATIC.FLU')

displayIsolines()

lastInstance = IsolineSpatialGroup(name='ISOLIN_1',
                    formula='An',
                    forceVisibility='yes',
                    smoothValues='yes',
                    group=[Groupspatial['1_DOMAIN']])

displayArrows()

displayArrows()

displayIsovalues()

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

displayArrowsOnMagnet()

result = checkPhysic()

Material['N35H_MAGNET'].propertyBH=PropertyBhMagnetOneDirection(br='1.21',
                                                                mur='1.05')


deleteArrows()

Scenario['REFERENCEVALUES'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.7_MAGNETOSTATIC.FLU')

displayIsovalues()

displayIsolines()

displayIsovalues()

saveProject()

SpatialCurve(name='SpatialCurve_1',
             compoundPath=CompoundPath['AIR_GAP_PATH'],
             formula=['B*N'])

displayIsovalues()

displayIsolines()

saveProject()

saveProject()

#! Mon May 11 08:20:10 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.7_MAGNETOSTATIC.FLU')

displayIsolines()

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsolines()

displayIsovalues()

cleanInvalidPaths()

cleanInvalidPaths()

Scenario['REFERENCEVALUES'].deleteAllResults()

deleteMesh()

ParameterGeom['MANGNET_ANGLE'].expression='20'


meshLines()

meshFaces()

saveProject()

Scenario['REFERENCEVALUES'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.7_MAGNETOSTATIC.FLU')

SpatialCurve(name='SpatialCurve_1',
             compoundPath=CompoundPath['AIR_GAP_PATH'],
             formula=['B*N'])

displayIsovalues()

Scenario['REFERENCEVALUES'].deleteAllResults()

deleteMesh()

ParameterGeom['TOOTH_THICK'].expression='7'


result = checkGeometry()

LinePropagated[193].delete()
deleteMesh()

saveProject()

#! Mon May 11 12:40:24 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.7_MAGNETOSTATIC.FLU')

saveProject()

deleteMesh()

ParameterGeom['TOOTH_THICK'].expression='8'


ParameterGeom['TOOTH_THICK'].expression='9'


