#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v1\MSAP_v1.0_A_THICKER.FLU\persistent\Jython_log\Project_PyFlux_Log_6.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Thu May 21 11:01:19 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['TURNS_NBR'].referenceValue=56.0


startMacroTransaction()
RegionFace['PH_A_M'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='4*TURNS_NBR',
                                                                                                      seriesParallel=AllInSeries(),
                                                                                                      electricComponent=CoilConductor['COIL_PH_A']))

RegionFace['PH_A_P'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='4*TURNS_NBR',
                                                                                                      seriesParallel=AllInSeries(),
                                                                                                      electricComponent=CoilConductor['COIL_PH_A']))

RegionFace['PH_B_M'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='4*TURNS_NBR',
                                                                                                      seriesParallel=AllInSeries(),
                                                                                                      electricComponent=CoilConductor['COIL_PH_B']))

RegionFace['PH_B_P'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='4*TURNS_NBR',
                                                                                                      seriesParallel=AllInSeries(),
                                                                                                      electricComponent=CoilConductor['COIL_PH_B']))

RegionFace['PH_C_M'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='4*TURNS_NBR',
                                                                                                      seriesParallel=AllInSeries(),
                                                                                                      electricComponent=CoilConductor['COIL_PH_C']))

RegionFace['PH_C_P'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='4*TURNS_NBR',
                                                                                                      seriesParallel=AllInSeries(),
                                                                                                      electricComponent=CoilConductor['COIL_PH_C']))

endMacroTransaction()

VariationParameter['TURNS_NBR'].name='TURNS_NBR_COIL'


saveProject()

startMacroTransaction()
Scenario['COUPLE_RELUCTANT'].name='COUPLE_DE_DETENTE'
endMacroTransaction()

deleteMesh()

ParameterGeom['MAGNET_ANGLE'].expression='32.5'


saveProject()

ParameterGeom['MAGNET_ANGLE'].name='MAGNET_ANGLE : Thicker 32.5 mm'


saveProject()

meshDomain()

Scenario['COUPLE_DE_DETENTE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['ANGPOS_ROTOR'],
                                                                                 limitMin=-6.0,
                                                                                 limitMax=6.0)]),
                 formula=['TorqueElecMag(ROTOR)'])

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['COUPLE_DE_DETENTE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['COUPLE_DE_DETENTE'].pilots['ANGPOS_ROTOR']=MultiValues(parameter=VariationParameter['ANGPOS_ROTOR'],
                                                                 intervals=[IntervalStepNumber(minValue=-3.0,
                                                                                               maxValue=3.0,
                                                                                               stepNumber=101)])
endMacroTransaction()

Scenario['COUPLE_DE_DETENTE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['ANGPOS_ROTOR'],
                                                                                 limitMin=-3.0,
                                                                                 limitMax=3.0)]),
                 formula=['TorqueElecMag(ROTOR)'])

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['COUPLE_DE_DETENTE'],
                  parameterValue=['ANGPOS_ROTOR=0.0'])

displayIsovalues()

displayIsovalues()

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['2_NO_VACUUM']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_2',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['4_NO_INFINITE']])

displayIsovalues()

lastInstance = GroupRegionFace(name='IRON_AND_MAGNETS',
                regionface=[RegionFace['STATOR_IRON'],
                            RegionFace['ROTOR_IRON'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_9']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_3',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['IRON_AND_MAGNETS']])

displayIsovalues()

Groupspatial['IRON_AND_MAGNETS'].regionface=[RegionFace['STATOR_IRON'],
                                             RegionFace['MAGNET_8'],
                                             RegionFace['MAGNET_9'],
                                             RegionFace['MAGNET_10'],
                                             RegionFace['MAGNET_1'],
                                             RegionFace['MAGNET_2'],
                                             RegionFace['MAGNET_3'],
                                             RegionFace['MAGNET_4'],
                                             RegionFace['MAGNET_5'],
                                             RegionFace['MAGNET_6'],
                                             RegionFace['ROTOR_IRON'],
                                             RegionFace['MAGNET_7']]


lastInstance = IsovalueSpatialGroup(name='ISOVAL_4',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['IRON_AND_MAGNETS']])

saveProject()

#! Thu May 21 15:10:38 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

displayIsovalues()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\Topologie_ref_zoom.png',width=1500,height=1000)
FaceAutomatic[1,2,3,4,5,6,8,9,10].setVisible()

FaceAutomatic[ALL].setInvisible()

FaceAutomatic[1,2,3,4,5,6,8].setVisible()

FaceAutomatic[6].setInvisible()

FaceAutomatic[8].setInvisible()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\Topologie_ref_zoom_stator.png',width=1500,height=1000)
FaceAutomatic[2,4,1,3,5].setVisible()

FaceAutomatic[5,1,3,4,2].setInvisible()

FaceAutomatic[ALL].setVisible()

FaceAutomatic[8,84,64,82].setVisible()

FaceAutomatic[ALL].setInvisible()

FaceAutomatic[82,84,64,8].setVisible()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\Topologie_ref_zoom_rotor.png',width=1500,height=1000)
printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\Topologie_ref_zoom_rotor.png',width=1500,height=1000)
saveProject()

#! Fri May 22 09:35:39 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

FaceAutomatic[ALL].setVisible()

saveProject()

#! Sun May 24 15:44:39 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mesh_ref_zoom.png',width=1500,height=1000)
printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mesh_ref.png',width=1500,height=1500)
displayIsovalues()

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

result = LineArcPivotCoord[20].computeLengthLines()

result = LineArcPivotCoord[29,2].computeLengthLines()

result = LineSegment[14].computeLengthLines()

result = LineSegment[19].computeLengthLines()

result = Line[287,14].computeLengthLines()

result = LineSegment[8].computeLengthLines()

saveProject()

#! Mon May 25 21:28:28 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

Material['COGENT_M400_50A_50HZ'].displayMagneticProperty(minimumBoundH=0.0,
                        maximumBoundH=10000.0)

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\M400-50A_plot.png',width=1500,height=500)
Material['N35H_MAGNET'].displayMagneticProperty(minimumBoundH=0.0,
                        maximumBoundH=10000.0)

Material['ST52_ROTOR_IRON'].displayMagneticProperty(minimumBoundH=0.0,
                        maximumBoundH=10000.0)

Scenario['REFERENCEVALUES'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsolines()

displayIsovalues()

saveProject()

