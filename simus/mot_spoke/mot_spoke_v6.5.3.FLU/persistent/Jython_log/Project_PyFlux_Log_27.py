#! Flux2D 25.0
#! Mon Jul 20 15:35:36 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

selectCurrentStep(activeScenario=Scenario['COUPLE_DETENTE'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'ANGPOS_ROTOR=0.0'])

PathArcCenterAngle(name='Path_3',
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
                   radius='17')


lastInstance = CompoundPath(name='DEMAG2',
             paths=[Path['PATH_4']],
             mechanicalSet=MechanicalSet['ROTOR'],
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

startMacroTransaction()
CompoundPath['DEMAG1'].paths=[Path['PATH_3']]

CompoundPath['DEMAG1'].mechanicalSet=MechanicalSet['ROTOR']

endMacroTransaction()

cleanInvalidPaths()

PathArcCenterAngle(name='PATH_5',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=400),
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['ROTOR'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='23.5')


lastInstance = CompoundPath(name='DEMAG3',
             paths=[Path['PATH_5']],
             mechanicalSet=MechanicalSet['ROTOR'],
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

PathArcCenterAngle(name='PATH_6',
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
             paths=[Path['PATH_6']],
             mechanicalSet=MechanicalSet['ROTOR'],
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

PathArcCenterAngle(name='PATH_7',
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
             paths=[Path['PATH_7']],
             mechanicalSet=MechanicalSet['ROTOR'],
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

saveProject()

CompoundPath['AIR_GAP_PATH'].setInvisible()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\tracedemesuredemag.png',width=1500,height=500)
CompoundPath['TEST'].setInvisible()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\tracedemesuredemag.png',width=1500,height=500)
selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM'],
                  parameterValue=['CURRENT=11.3',
                                  'POS_INI=-38.0',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

SpatialCurve(name='SpatialCurve_1',
             compoundPath=CompoundPath['DEMAG1'],
             formula=['B*T'])

Curve2d['SPATIALCURVE_1'].visible=0

Curve3d['EVOLUTIVECURVE3D_1'].visible=0

SpatialCurve(name='SpatialCurve_2',
             compoundPath=CompoundPath['DEMAG2'],
             formula=['B*T'])

SpatialCurve(name='SpatialCurve_3',
             compoundPath=CompoundPath['DEMAG3'],
             formula=['B*T'])

Curve2d['SPATIALCURVE_3'].visible=0

Curve2d['SPATIALCURVE_2'].visible=0

SpatialCurve(name='SpatialCurve_4',
             compoundPath=CompoundPath['DEMAG4'],
             formula=['B*T'])

SpatialCurve(name='SpatialCurve_5',
             compoundPath=CompoundPath['DEMAG5'],
             formula=['B*T'])

SpatialCurve(name='SpatialCurve_6',
             compoundPath=CompoundPath['DEMAG1'],
             formula=['B*T'])

cleanInvalidPaths()

cleanInvalidPaths()

displayArrows()

Scenario(name='DEFLUX_2000RPM_5Amm2')

startMacroTransaction()

Scenario['DEFLUX_2000RPM_5Amm2'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                            intervals=[IntervalStepNumber(minValue=0.0,
                                                                                          maxValue=0.006,
                                                                                          stepNumber=51)]))

Scenario['DEFLUX_2000RPM_5Amm2'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                          value=5.65))

Scenario['DEFLUX_2000RPM_5Amm2'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                          value=-36.5))

endMacroTransaction()

Scenario['DEFLUX_2000RPM_5Amm2'].printConfiguration(mode=-1)

Scenario['DEFLUX_2000RPM_5AMM2'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

SpatialCurve(name='SpatialCurve_7',
             compoundPath=CompoundPath['DEMAG1'],
             formula=['B*T'])

SpatialCurve(name='SpatialCurve_8',
             compoundPath=CompoundPath['DEMAG2'],
             formula=['B*T'])

SpatialCurve(name='SpatialCurve_9',
             compoundPath=CompoundPath['DEMAG3'],
             formula=['B*T'])

SpatialCurve(name='SpatialCurve_10',
             compoundPath=CompoundPath['DEMAG4'],
             formula=['B*T'])

SpatialCurve(name='SpatialCurve_11',
             compoundPath=CompoundPath['DEMAG5'],
             formula=['B*T'])

Curve2d['SPATIALCURVE_4'].visible=0

Curve2d['SPATIALCURVE_8'].visible=0

Curve2d['SPATIALCURVE_7'].visible=0

Curve2d['SPATIALCURVE_9'].visible=0

Curve2d['SPATIALCURVE_6'].visible=0

Curve2d['SPATIALCURVE_5'].visible=0

Curve2d['SPATIALCURVE_11'].visible=0

Curve2d['SPATIALCURVE_10'].visible=0

displayArrows()

selectCurrentStep(activeScenario=Scenario['DEFLUX_2000RPM_5AMM2'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INI=-36.5',
                                  'TIME=0.006'])

Scenario['DEFLUX_2000RPM_5AMM2'].deleteAllResults()

startMacroTransaction()
Scenario['DEFLUX_2000RPM_5AMM2'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                             value=-36.0)
endMacroTransaction()

Scenario['DEFLUX_2000RPM_5AMM2'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

saveProject()

SpatialCurve(name='SpatialCurve_12',
             compoundPath=CompoundPath['DEMAG1'],
             formula=['B*T'])

result = PointPropagated[505].computePointDistance(point=[Point[496]])

cleanInvalidPaths()

startMacroTransaction()
Scenario['600RPM_11_3A'].pilots['POS_INI']=MonoValue(parameter=VariationParameter['POS_INI'],
                                                     value=-25.0)
endMacroTransaction()

startMacroTransaction()
Scenario['600RPM_11_3A'].pilots['SPEED']=MonoValue(parameter=VariationParameter['SPEED'],
                                                   value=391.0)
endMacroTransaction()

startMacroTransaction()
Scenario['600RPM_11_3A'].name='391RPM_11_3A : 0.02s pour 600rpm periode complete'
endMacroTransaction()

startMacroTransaction()
Scenario['600RPM_5_65A'].pilots['SPEED']=MonoValue(parameter=VariationParameter['SPEED'],
                                                   value=632.0)
Scenario['600RPM_5_65A'].name='632RPM_5_65A'
endMacroTransaction()

Scenario['391RPM_11_3A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

Scenario['632RPM_5_65A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

saveProject()

selectCurrentStep(activeScenario=Scenario['391RPM_11_3A'],
                  parameterValue=['CURRENT=11.3',
                                  'SPEED=391.0',
                                  'POS_INI=-25.0',
                                  'TIME=0.0'])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_1\induc_aimants_11.3A_391rpm.png',width=1000,height=1000)
printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_1\induc_aimants_11.3A_391rpm.png',width=1000,height=1000)
saveProject()

