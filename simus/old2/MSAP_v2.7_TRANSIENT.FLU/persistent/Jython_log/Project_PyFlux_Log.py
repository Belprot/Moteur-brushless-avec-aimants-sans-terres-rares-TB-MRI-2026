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

DeleteCurrentApplication()

lastInstance = ApplicationMagneticTransient2D(domain2D=Domain2DPlane(lengthUnit=LengthUnit['MILLIMETER'],
                                                      depth='40*KF'),
                               coilCoefficient=CoilCoefficientAutomatic(),
                               transientInitialization=TransientInitializationZeroInitialSolution())

saveProjectAs('MSAP_v2.7_TRANSIENT.FLU')

