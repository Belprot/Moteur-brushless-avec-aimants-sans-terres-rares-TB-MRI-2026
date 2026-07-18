#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

cleanInvalidPaths()

PathStraightLine2PTS(name='Path_4',
                     pathDiscretization=IntervalPathDiscretization(intervalNumber=100),
                     regionFace='MAGNET_1',
                     color=Color['White'],
                     visibility=Visibility['VISIBLE'],
                     startPoint=PathPoint(coordSys=CoordSys['ROTOR'],
                                          uvw=['14.2', 'Atan2d(3.5,14.2)']),
                     endPoint=PathPoint(coordSys=CoordSys['ROTOR'],
                                        uvw=['32.6', 'Atan2d(3.5,32.6)']))


lastInstance = CompoundPath(name='DEMAG_3',
             paths=[Path['PATH_4']],
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

CompoundPath['COMPOUNDPATH_1','DEMAG_3','DEMAG_1'].delete()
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
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

saveProject()

PathStraightLine2PTS(name='PATH_3',
                     pathDiscretization=IntervalPathDiscretization(intervalNumber=100),
                     regionFace='MAGNET_1',
                     color=Color['White'],
                     visibility=Visibility['VISIBLE'],
                     startPoint=PathPoint(coordSys=CoordSys['ROTOR'],
                                          uvw=['14.2', 'Atan2D(3,14)']),
                     endPoint=PathPoint(coordSys=CoordSys['ROTOR'],
                                        uvw=['32.6', 'Atan2d(3,32.6)']))


lastInstance = CompoundPath(name='DEMAG_2',
             paths=[Path['PATH_3']],
             mechanicalSet=MechanicalSet['ROTOR'],
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

saveProject()

cleanInvalidPaths()

cleanInvalidPaths()

saveProject()

closeProject()

exit()
