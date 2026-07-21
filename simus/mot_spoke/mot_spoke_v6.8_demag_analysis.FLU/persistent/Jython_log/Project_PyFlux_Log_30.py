#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\mot_spoke_v6.8.FLU\persistent\Jython_log\Project_PyFlux_Log_29.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Mon Jul 20 10:49:39 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

Curve2d['DEMAG5'].visible=0

Curve2d['SPATIALCURVE_2'].visible=0

Curve2d['DEMAG3'].visible=0

Curve2d['DEMAG4'].visible=0

Curve2d['DEMAG2'].visible=0

Curve2d['DEMAG1'].visible=0

result = Scenario['TEST_DEFLUX_2000RPM'].clone(name='DELFUX_2000RPM_5Amm2')

startMacroTransaction()
Scenario['DELFUX_2000RPM_5AMM2'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                             value=5.65)
Scenario['DELFUX_2000RPM_5AMM2'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                             value=-36.6)
endMacroTransaction()

startMacroTransaction()
Scenario['DELFUX_2000RPM_5AMM2'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                            intervals=[IntervalStepNumber(minValue=0.0,
                                                                                          maxValue=0.002,
                                                                                          stepNumber=10)])
endMacroTransaction()

Scenario['DELFUX_2000RPM_5AMM2'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

Curve3d['PARAMETRIZEDSPATIALPATHCURVE3D_1'].visible=0

Curve3d['PARAMETRIZEDSPATIALPATHCURVE3D_2'].visible=0

ParametrizedSpatialPathCurve3D(name='ParametrizedSpatialPathCurve3D_3',
                               compoundPath=CompoundPath['DEMAG_1'],
                               evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                                           currentValue=5.65),
                                                                         SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                                           currentValue=-36.6),
                                                                         SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                                           currentValue=2000.0),
                                                                         SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                               limitMin=0.0,
                                                                                               limitMax=0.002)]),
                               formula=['B*N'])

Scenario['600RPM_11_3A'].deleteAllResults()

Scenario['DELFUX_2000RPM_5AMM2'].deleteAllResults()

startMacroTransaction()
Scenario['DELFUX_2000RPM_5AMM2'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                            intervals=[IntervalStepNumber(minValue=0.0,
                                                                                          maxValue=0.006,
                                                                                          stepNumber=51)])
endMacroTransaction()

Scenario['DELFUX_2000RPM_5AMM2'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

Curve3d['PARAMETRIZEDSPATIALPATHCURVE3D_3'].visible=0

ParametrizedSpatialPathCurve3D(name='ParametrizedSpatialPathCurve3D_4',
                               compoundPath=CompoundPath['AIR_GAP_PATH'],
                               evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                                           currentValue=5.65),
                                                                         SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                                           currentValue=-36.6),
                                                                         SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                                           currentValue=2000.0),
                                                                         SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                               limitMin=0.0,
                                                                                               limitMax=0.006)]),
                               formula=['B*N'])

saveProjectAs('mot_spoke_v6.8_demag_analysis.FLU')

CompoundPath['DEMAG_1','DEMAG_2','DEMAG_3','DEMAG_4','DEMAG_5'].delete()
PathArcCenterAngle(name='Path_1',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=360),
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['ROTOR'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='15')


lastInstance = CompoundPath(name='DEMAG1',
             paths=[Path['PATH_1']],
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

cleanInvalidPaths()

selectCurrentStep(activeScenario=Scenario['COUPLE_DETENTE'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'ANGPOS_ROTOR=0.0'])

cleanInvalidPaths()

Scenario['INDUCTION_A_OMEGA_B_IREF','COUPLE_FCT_COURANT_2','COUPLE_FCT_COURANT_1','COUPLE_DETENTE_TEMPS','COUPLE_DETENTE','BALAYAGE_ANGLE_INIT_PRECIS','BALAYAGE_ANGLE_INIT','PARAM_MAGNET_SIZE','PARAM_MAGNET_SIZE_2','PARAM_MAGNET_SIZE_3','TENSION_INDUITE_MOUVEMENT','TRIANGLE_FLUX','OPTI_TROU_ENTREFERE','OPTI_FLUX_BAR'].delete()
PathArcCenterAngle(name='Path_3',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=360),
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['ROTOR'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='17')


lastInstance = CompoundPath(name='DEMAG2',
             paths=[Path['PATH_3']],
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

PathArcCenterAngle(name='PATH_4',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=360),
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['ROTOR'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='23.5')


lastInstance = CompoundPath(name='DEMAG3',
             paths=[Path['PATH_4']],
             mechanicalSet=MechanicalSet['ROTOR'],
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

cleanInvalidPaths()

PathArcCenterAngle(name='PATH_5',
                   pathDiscretization=DistancePathDiscretization(distance=0.2),
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['ROTOR'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='32',
                   previousPath=Path['PATH_4'])


CompoundPath['DEMAG3'].paths=[Path['PATH_4'],
                              Path['PATH_5']]


cleanInvalidPaths()

SpatialCurve(name='SpatialCurve_3',
             compoundPath=CompoundPath['DEMAG3'],
             formula=['B*N'])

Curve2d['SPATIALCURVE_3'].visible=0

CompoundPath['DEMAG3'].delete()
Path[2].setInvisible()

cleanInvalidPaths()

Path[2].setVisible()

Scenario(name='Scenario_1')

startMacroTransaction()

Scenario['Scenario_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                  intervals=[IntervalStepValue(minValue=0.0,
                                                                               maxValue=0.001,
                                                                               stepValue=0.001)]))

Scenario['Scenario_1'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                value=0.0))

Scenario['Scenario_1'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                value=0.0))

endMacroTransaction()

Scenario['Scenario_1'].printConfiguration(mode=-1)

Scenario['SCENARIO_1'].solve(projectName='mot_spoke_v6.8_demag_analysis.FLU')

selectCurrentStep(activeScenario=Scenario['SCENARIO_1'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'TIME=0.0'])

cleanInvalidPaths()

cleanInvalidPaths()

cleanInvalidPaths()

cleanInvalidPaths()

PathArcCenterAngle(name='PATH_4',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=400),
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['ROTOR'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='23.5')


lastInstance = CompoundPath(name='CompoundPath_1',
             paths=[Path['PATH_4']],
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

cleanInvalidPaths()

startMacroTransaction()
CompoundPath['COMPOUNDPATH_1'].paths=[Path['PATH_4']]

CompoundPath['COMPOUNDPATH_1'].name='DEMAG3'

endMacroTransaction()

cleanInvalidPaths()

PathArcCenterAngle(name='Path_5',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=720),
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['ROTOR'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='30')


lastInstance = CompoundPath(name='DEMAG4',
             paths=[Path['PATH_5']],
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

PathArcCenterAngle(name='Path_6',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=720),
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['ROTOR'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='32')


lastInstance = CompoundPath(name='DEMAG5',
             paths=[Path['PATH_6']],
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

saveProject()

cleanInvalidPaths()

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM'],
                  parameterValue=['CURRENT=11.3',
                                  'POS_INI=-37.7',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

SpatialCurve(name='SpatialCurve_4',
             compoundPath=CompoundPath['DEMAG1'],
             formula=['B*N'])

displayArrows()

SpatialCurve(name='SpatialCurve_5',
             compoundPath=CompoundPath['AIR_GAP_PATH'],
             formula=['B*T'])

displayArrows()

displayArrows()

displayArrows()

Curve3d['PARAMETRIZEDSPATIALPATHCURVE3D_4'].visible=0

displayArrows()

displayIsolines()

displayIsolines()

SpatialCurve(name='SpatialCurve_6',
             compoundPath=CompoundPath['DEMAG1'],
             formula=['ModV(B)'])

SpatialCurve(name='SpatialCurve_7',
             compoundPath=CompoundPath['DEMAG1'],
             formula=['ModV(B)',
                      'B*N',
                      'B*T'])

Curve2d['SPATIALCURVE_6'].visible=0

Curve2d['SPATIALCURVE_5'].visible=0

Curve2d['SPATIALCURVE_4'].visible=0

SpatialCurve(name='SpatialCurve_8',
             compoundPath=CompoundPath['AIR_GAP_PATH'],
             formula=['B*T'])

Curve2d['SPATIALCURVE_8'].visible=0

SpatialCurve(name='SpatialCurve_9',
             compoundPath=CompoundPath['DEMAG2'],
             formula=['ModV(B)',
                      'B*N',
                      'B*T'])

SpatialCurve(name='SpatialCurve_10',
             compoundPath=CompoundPath['DEMAG3'],
             formula=['ModV(B)',
                      'B*N',
                      'B*T'])

SpatialCurve(name='SpatialCurve_11',
             compoundPath=CompoundPath['DEMAG4'],
             formula=['ModV(B)',
                      'B*N',
                      'B*T'])

Curve2d['SPATIALCURVE_11'].visible=0

SpatialCurve(name='SpatialCurve_12',
             compoundPath=CompoundPath['DEMAG4'],
             formula=['ModV(B)',
                      'B*N',
                      'B*T'])

SpatialCurve(name='SpatialCurve_13',
             compoundPath=CompoundPath['DEMAG5'],
             formula=['ModV(B)',
                      'B*N',
                      'B*T'])

displayArrows()

selectCurrentStep(activeScenario=Scenario['DELFUX_2000RPM_5AMM2'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INI=-36.6',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

Curve2d['SPATIALCURVE_10'].visible=0

Curve2d['SPATIALCURVE_12'].visible=0

Curve2d['SPATIALCURVE_13'].visible=0

Curve2d['SPATIALCURVE_7'].visible=0

Curve2d['SPATIALCURVE_9'].visible=0

selectCurrentStep(activeScenario=Scenario['DELFUX_2000RPM_5AMM2'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INI=-36.6',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

SpatialCurve(name='SpatialCurve_14',
             compoundPath=CompoundPath['DEMAG1'],
             formula=['B*T'])

selectCurrentStep(activeScenario=Scenario['DELFUX_2000RPM_5AMM2'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INI=-36.6',
                                  'SPEED=2000.0',
                                  'TIME=1.2E-4'])

SpatialCurve(name='SpatialCurve_15',
             compoundPath=CompoundPath['DEMAG1'],
             formula=['B*T'])

Curve2d['SPATIALCURVE_15'].visible=0

SpatialCurve(name='SpatialCurve_16',
             compoundPath=CompoundPath['DEMAG2'],
             formula=['B*T'])

Curve2d['SPATIALCURVE_14'].visible=0

Curve2d['SPATIALCURVE_16'].visible=0

SpatialCurve(name='SpatialCurve_17',
             compoundPath=CompoundPath['DEMAG3'],
             formula=['B*T'])

Curve2d['SPATIALCURVE_17'].visible=0

selectCurrentStep(activeScenario=Scenario['DELFUX_2000RPM_5AMM2'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INI=-36.6',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

SpatialCurve(name='SpatialCurve_18',
             compoundPath=CompoundPath['DEMAG2'],
             formula=['B*T'])

Curve2d['SPATIALCURVE_18'].visible=0

SpatialCurve(name='SpatialCurve_19',
             compoundPath=CompoundPath['DEMAG3'],
             formula=['B*T'])

Curve2d['SPATIALCURVE_19'].visible=0

SpatialCurve(name='SpatialCurve_20',
             compoundPath=CompoundPath['DEMAG4'],
             formula=['B*T'])

Curve2d['SPATIALCURVE_20'].visible=0

SpatialCurve(name='SpatialCurve_21',
             compoundPath=CompoundPath['DEMAG5'],
             formula=['B*T'])

Curve2d['SPATIALCURVE_21'].visible=0

cleanInvalidPaths()

startMacroTransaction()
CompoundPath['DEMAG1'].paths=[Path['PATH_1']]

CompoundPath['DEMAG1'].mechanicalSet=MechanicalSet['ROTOR']

endMacroTransaction()

cleanInvalidPaths()

cleanInvalidPaths()

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM'],
                  parameterValue=['CURRENT=11.3',
                                  'POS_INI=-37.7',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

displayArrows()

displayArrows()

displayIsovalues()

displayIsovalues()

startMacroTransaction()
Scenario['600RPM_11_3A'].pilots['SPEED']=MonoValue(parameter=VariationParameter['SPEED'],
                                                   value=387.0)
Scenario['600RPM_11_3A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                     value=-25.0)
Scenario['600RPM_11_3A'].name='387RPM_11_3A'
endMacroTransaction()

startMacroTransaction()
Scenario['600RPM_5_65A'].pilots['SPEED']=MonoValue(parameter=VariationParameter['SPEED'],
                                                   value=603.0)
Scenario['600RPM_5_65A'].name='603RPM_5_65A'
endMacroTransaction()

Scenario['387RPM_11_3A'].solve(projectName='mot_spoke_v6.8_demag_analysis.FLU')

saveProject()

Scenario['603RPM_5_65A'].solve(projectName='mot_spoke_v6.8_demag_analysis.FLU')

saveProject()

selectCurrentStep(activeScenario=Scenario['387RPM_11_3A'],
                  parameterValue=['CURRENT=11.3',
                                  'SPEED=387.0',
                                  'POS_INI=-25.0',
                                  'TIME=0.0'])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_2\induc_aimants_11.3A_387rpm.png',width=1000,height=1000)
saveProject()

