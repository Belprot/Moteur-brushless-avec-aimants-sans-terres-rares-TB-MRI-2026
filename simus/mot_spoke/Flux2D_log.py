#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

PathStraightLine2PTS(name='Path_4',
                     pathDiscretization=IntervalPathDiscretization(intervalNumber=100),
                     regionFace='MAGNET_1',
                     color=Color['White'],
                     visibility=Visibility['VISIBLE'],
                     startPoint=PathPoint(coordSys=CoordSys['ROTOR'],
                                          uvw=['14.2', 'Atan2d(-3,14)']),
                     endPoint=PathPoint(coordSys=CoordSys['ROTOR'],
                                        uvw=['32.7', 'Atan2d(-3,32.7)']))


cleanInvalidPaths()

cleanInvalidPaths()

CompoundPath['DEMAG_2'].delete()
CompoundPath['DEMAG_1'].delete()
PathStraightLine2PTS(name='Path_1',
                     pathDiscretization=IntervalPathDiscretization(intervalNumber=100),
                     regionFace='MAGNET_1',
                     color=Color['White'],
                     visibility=Visibility['VISIBLE'],
                     startPoint=PathPoint(coordSys=CoordSys['ROTOR'],
                                          uvw=['14.2', 'Atan2d(-3,14)']),
                     endPoint=PathPoint(coordSys=CoordSys['ROTOR'],
                                        uvw=['32.7', 'Atan2d(-3,32.7)']))


lastInstance = CompoundPath(name='DEMAG_3',
             paths=[Path['PATH_1']],
             mechanicalSet=MechanicalSet['ROTOR'],
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

CompoundPath['DEMAG_3'].name='DEMAG_5'


cleanInvalidPaths()

PathStraightLine2PTS(name='PATH_3',
                     pathDiscretization=IntervalPathDiscretization(intervalNumber=100),
                     regionFace='MAGNET_1',
                     color=Color['White'],
                     visibility=Visibility['VISIBLE'],
                     startPoint=PathPoint(coordSys=CoordSys['ROTOR'],
                                          uvw=['14.2', 'Atan2d(3,14)']),
                     endPoint=PathPoint(coordSys=CoordSys['ROTOR'],
                                        uvw=['32.7', 'Atan2d(3,32.7)']))


lastInstance = CompoundPath(name='DEMAG_1',
             paths=[Path['PATH_3']],
             mechanicalSet=MechanicalSet['ROTOR'],
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

PathStraightLine2PTS(name='PATH_4',
                     pathDiscretization=IntervalPathDiscretization(intervalNumber=100),
                     regionFace='MAGNET_1',
                     color=Color['White'],
                     visibility=Visibility['VISIBLE'],
                     startPoint=PathPoint(coordSys=CoordSys['ROTOR'],
                                          uvw=['14.2', '0']),
                     endPoint=PathPoint(coordSys=CoordSys['ROTOR'],
                                        uvw=['32.7', '0']))


cleanInvalidPaths()

PathStraightLine2PTS(name='Path_4',
                     pathDiscretization=IntervalPathDiscretization(intervalNumber=100),
                     regionFace='MAGNET_1',
                     color=Color['White'],
                     visibility=Visibility['VISIBLE'],
                     startPoint=PathPoint(coordSys=CoordSys['ROTOR'],
                                          uvw=['13.9', '0']),
                     endPoint=PathPoint(coordSys=CoordSys['ROTOR'],
                                        uvw=['32.6', '0']))


lastInstance = CompoundPath(name='DEMAG_3',
             paths=[Path['PATH_4']],
             mechanicalSet=MechanicalSet['ROTOR'],
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

saveProject()

selectCurrentStep(activeScenario=Scenario['TENSION_INDUITE_MOUVEMENT'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=6.0E-4'])

selectCurrentStep(activeScenario=Scenario['TENSION_INDUITE_MOUVEMENT'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.03'])

selectCurrentStep(activeScenario=Scenario['TENSION_INDUITE_MOUVEMENT'],
                  parameterValue=['CURRENT=0.0',
                                  'POS_INI=0.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

cleanInvalidPaths()

saveProjectAs('mot_spoke_v6.8_demag.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

CompoundPath['DEMAG_1','DEMAG_5','DEMAG_3'].deleteForce()
deleteMesh()

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['14.2',
                      'atan2d(3,14.2)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['14.2',
                      'Atan2d(-3,14.2)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['14.2',
                      'Atan2d(-1.5,14.2)'],
                 nature=Nature['STANDARD'])

saveProject()

closeProject()

exit()
