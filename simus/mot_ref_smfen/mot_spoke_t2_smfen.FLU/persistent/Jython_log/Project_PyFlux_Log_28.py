#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\mot_spoke_v6.8.FLU\persistent\Jython_log\Project_PyFlux_Log_27.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Thu Jul 16 14:38:58 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                         value=5.65))
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                         value=-26.5))
Scenario['TEST_DEFLUX_2000RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                         value=608.0))
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                           intervals=[IntervalStepNumber(minValue=0.0,
                                                                                         maxValue=1.0E-4,
                                                                                         stepNumber=10)])
endMacroTransaction()

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM'].name='INDUCTION_A_OMEGA_B_IREF'
endMacroTransaction()

Scenario['INDUCTION_A_OMEGA_B_IREF'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

Scenario['INDUCTION_A_OMEGA_B_IREF'].deleteAllResults()

startMacroTransaction()
Scenario['INDUCTION_A_OMEGA_B_IREF'].pilots['SPEED']=MonoValue(parameter=VariationParameter['SPEED'],
                                                               value=603.0)
endMacroTransaction()

Scenario['INDUCTION_A_OMEGA_B_IREF'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

saveProject()

result = Scenario['TEST_DEFLUX_1500RPM'].clone(name='TEST_DEFLUX_2000RPM')

startMacroTransaction()
Scenario['TEST_DEFLUX_2000RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                         value=11.3))
Scenario['TEST_DEFLUX_2000RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['POS_INI'],
                                                         value=-37.7))
Scenario['TEST_DEFLUX_2000RPM'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                         value=2000.0))
Scenario['TEST_DEFLUX_2000RPM'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                           intervals=[IntervalStepNumber(minValue=0.0,
                                                                                         maxValue=0.001,
                                                                                         stepNumber=10)])
endMacroTransaction()

Scenario['TEST_DEFLUX_2000RPM'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

Scenario['TEST_DEFLUX_2000RPM'].continueToSolve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU',
                                                option='IterateOnNonConvergentSteps')

selectCurrentStep(activeScenario=Scenario['TENSION_INDUITE_MOUVEMENT'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

lastInstance = GroupRegionFace(name='Groupspatial_4',
                regionface=[RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_4',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_4']])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_2\induc_aimants_0A_600rpm.png',width=1000,height=1000)
selectCurrentStep(activeScenario=Scenario['INDUCTION_A_OMEGA_B_IREF'],
                  parameterValue=['CURRENT=5.65',
                                  'POS_INI=-26.5',
                                  'SPEED=603.0',
                                  'TIME=0.0'])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_2\induc_aimants_5.65A_603rpm.png',width=1500,height=1500)
selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM'],
                  parameterValue=['CURRENT=11.3',
                                  'POS_INI=-37.7',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_2\induc_aimants_11.3A_2000rpm.png',width=1000,height=1000)
saveProject()

saveProject()

#! Fri Jul 17 13:22:31 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

CompoundPath['TEST'].deleteForce()
cleanInvalidPaths()

selectCurrentStep(activeScenario=Scenario['TENSION_INDUITE_MOUVEMENT'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

PathStraightLine2PTS(name='Path_1',
                     pathDiscretization=IntervalPathDiscretization(intervalNumber=50),
                     regionFace='MAGNET_1',
                     color=Color['White'],
                     visibility=Visibility['VISIBLE'],
                     startPoint=PathPoint(coordSys=CoordSys['ROTOR'],
                                          uvw=['14', '0']),
                     endPoint=PathPoint(coordSys=CoordSys['ROTOR'],
                                        uvw=['32.5', '0']))


lastInstance = CompoundPath(name='demag_1',
             paths=[Path['PATH_1']],
             mechanicalSet=MechanicalSet['ROTOR'],
             color=Color['Red'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

selectCurrentStep(activeScenario=Scenario['TENSION_INDUITE_MOUVEMENT'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.03'])

selectCurrentStep(activeScenario=Scenario['TENSION_INDUITE_MOUVEMENT'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.0154'])

SpatialCurve(name='SpatialCurve_1',
             compoundPath=CompoundPath['DEMAG_1'],
             formula=['B*T'])

selectCurrentStep(activeScenario=Scenario['TENSION_INDUITE_MOUVEMENT'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.03'])

Curve2d['SPATIALCURVE_1'].visible=0

SpatialCurve(name='SpatialCurve_2',
             compoundPath=CompoundPath['DEMAG_1'],
             formula=['ModV(B)',
                      'B*N',
                      'B*T'])

saveProject()

#! Fri Jul 17 14:05:13 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

IsovalueSpatialGroup['1_ISOVAL_DOMAIN','2_ISOVAL_NO_VACUUM','3_ISOVAL_VACUUM','4_ISOVAL_NO_INFINITE','ISOVAL_1','ISOVAL_2','ISOVAL_3'].delete()
CurveVariation3D['EVOLUTIVECURVE3D_1','EVOLUTIVECURVE3D_2','EVOLUTIVECURVE3D_3','EVOLUTIVECURVE3D_4','EVOLUTIVECURVE3D_5'].delete()
CurveVariation2D['ELTORQ_ROTOR','ELTORQ_ROTOR1','ELTORQ_ROTOR10','ELTORQ_ROTOR100','ELTORQ_ROTOR101','ELTORQ_ROTOR102','ELTORQ_ROTOR103','ELTORQ_ROTOR104','ELTORQ_ROTOR105','ELTORQ_ROTOR106','ELTORQ_ROTOR107','ELTORQ_ROTOR108','ELTORQ_ROTOR109','ELTORQ_ROTOR11','ELTORQ_ROTOR110','ELTORQ_ROTOR111','ELTORQ_ROTOR112','ELTORQ_ROTOR113','ELTORQ_ROTOR114','ELTORQ_ROTOR115','ELTORQ_ROTOR116','ELTORQ_ROTOR117','ELTORQ_ROTOR118','ELTORQ_ROTOR119','ELTORQ_ROTOR12','ELTORQ_ROTOR120','ELTORQ_ROTOR121','ELTORQ_ROTOR122','ELTORQ_ROTOR123','ELTORQ_ROTOR124','ELTORQ_ROTOR125','ELTORQ_ROTOR126','ELTORQ_ROTOR127','ELTORQ_ROTOR128','ELTORQ_ROTOR129','ELTORQ_ROTOR13','ELTORQ_ROTOR130','ELTORQ_ROTOR131','ELTORQ_ROTOR132','ELTORQ_ROTOR133','ELTORQ_ROTOR134','ELTORQ_ROTOR135','ELTORQ_ROTOR136','ELTORQ_ROTOR137','ELTORQ_ROTOR138','ELTORQ_ROTOR139','ELTORQ_ROTOR14','ELTORQ_ROTOR140','ELTORQ_ROTOR141','ELTORQ_ROTOR142','ELTORQ_ROTOR143','ELTORQ_ROTOR144','ELTORQ_ROTOR145','ELTORQ_ROTOR146','ELTORQ_ROTOR147','ELTORQ_ROTOR148','ELTORQ_ROTOR149','ELTORQ_ROTOR15','ELTORQ_ROTOR150','ELTORQ_ROTOR151','ELTORQ_ROTOR152','ELTORQ_ROTOR153','ELTORQ_ROTOR154','ELTORQ_ROTOR155','ELTORQ_ROTOR156','ELTORQ_ROTOR157','ELTORQ_ROTOR158','ELTORQ_ROTOR159','ELTORQ_ROTOR16','ELTORQ_ROTOR160','ELTORQ_ROTOR161','ELTORQ_ROTOR162','ELTORQ_ROTOR163','ELTORQ_ROTOR164','ELTORQ_ROTOR165','ELTORQ_ROTOR166','ELTORQ_ROTOR167','ELTORQ_ROTOR168','ELTORQ_ROTOR169','ELTORQ_ROTOR17','ELTORQ_ROTOR170','ELTORQ_ROTOR171','ELTORQ_ROTOR172','ELTORQ_ROTOR173','ELTORQ_ROTOR174','ELTORQ_ROTOR175','ELTORQ_ROTOR176','ELTORQ_ROTOR18','ELTORQ_ROTOR19','ELTORQ_ROTOR2','ELTORQ_ROTOR20','ELTORQ_ROTOR21','ELTORQ_ROTOR22','ELTORQ_ROTOR23','ELTORQ_ROTOR24','ELTORQ_ROTOR25','ELTORQ_ROTOR26','ELTORQ_ROTOR27','ELTORQ_ROTOR28','ELTORQ_ROTOR29','ELTORQ_ROTOR3','ELTORQ_ROTOR30','ELTORQ_ROTOR31','ELTORQ_ROTOR32','ELTORQ_ROTOR33','ELTORQ_ROTOR34','ELTORQ_ROTOR35','ELTORQ_ROTOR36','ELTORQ_ROTOR37','ELTORQ_ROTOR38','ELTORQ_ROTOR39','ELTORQ_ROTOR4','ELTORQ_ROTOR40','ELTORQ_ROTOR41','ELTORQ_ROTOR42','ELTORQ_ROTOR43','ELTORQ_ROTOR44','ELTORQ_ROTOR45','ELTORQ_ROTOR46','ELTORQ_ROTOR47','ELTORQ_ROTOR48','ELTORQ_ROTOR49','ELTORQ_ROTOR5','ELTORQ_ROTOR50','ELTORQ_ROTOR51','ELTORQ_ROTOR52','ELTORQ_ROTOR53','ELTORQ_ROTOR54','ELTORQ_ROTOR55','ELTORQ_ROTOR56','ELTORQ_ROTOR57','ELTORQ_ROTOR58','ELTORQ_ROTOR59','ELTORQ_ROTOR6','ELTORQ_ROTOR60','ELTORQ_ROTOR61','ELTORQ_ROTOR62','ELTORQ_ROTOR63','ELTORQ_ROTOR64','ELTORQ_ROTOR65','ELTORQ_ROTOR66','ELTORQ_ROTOR67','ELTORQ_ROTOR68','ELTORQ_ROTOR69','ELTORQ_ROTOR7','ELTORQ_ROTOR70','ELTORQ_ROTOR71','ELTORQ_ROTOR72','ELTORQ_ROTOR73','ELTORQ_ROTOR74','ELTORQ_ROTOR75','ELTORQ_ROTOR76','ELTORQ_ROTOR77','ELTORQ_ROTOR78','ELTORQ_ROTOR79','ELTORQ_ROTOR8','ELTORQ_ROTOR80','ELTORQ_ROTOR81','ELTORQ_ROTOR82','ELTORQ_ROTOR83','ELTORQ_ROTOR84','ELTORQ_ROTOR85','ELTORQ_ROTOR86','ELTORQ_ROTOR87','ELTORQ_ROTOR88','ELTORQ_ROTOR89','ELTORQ_ROTOR9','ELTORQ_ROTOR90','ELTORQ_ROTOR91','ELTORQ_ROTOR92','ELTORQ_ROTOR93','ELTORQ_ROTOR94','ELTORQ_ROTOR95','ELTORQ_ROTOR96','ELTORQ_ROTOR97','ELTORQ_ROTOR98','ELTORQ_ROTOR99'].delete()
saveProject()

cleanInvalidPaths()

selectCurrentStep(activeScenario=Scenario['TENSION_INDUITE_MOUVEMENT'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

PathStraightLine2PTS(name='Path_3',
                     pathDiscretization=IntervalPathDiscretization(intervalNumber=100),
                     regionFace='MAGNET_1',
                     color=Color['White'],
                     visibility=Visibility['VISIBLE'],
                     startPoint=PathPoint(coordSys=CoordSys['ROTOR'],
                                          uvw=['14', '4']),
                     endPoint=PathPoint(coordSys=CoordSys['ROTOR'],
                                        uvw=['32.6', '4*cos(32.5)']))


cleanInvalidPaths()

PathStraightLine2PTS(name='Path_3',
                     pathDiscretization=IntervalPathDiscretization(intervalNumber=50),
                     regionFace='MAGNET_1',
                     color=Color['White'],
                     visibility=Visibility['VISIBLE'],
                     startPoint=PathPoint(coordSys=CoordSys['ROTOR'],
                                          uvw=['14', '4']),
                     endPoint=PathPoint(coordSys=CoordSys['ROTOR'],
                                        uvw=['32.6', '4*COS(32.6)']))


lastInstance = CompoundPath(name='CompoundPath_1',
             paths=[Path['PATH_3']],
             mechanicalSet=MechanicalSet['ROTOR'],
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

cleanInvalidPaths()

saveProject()

