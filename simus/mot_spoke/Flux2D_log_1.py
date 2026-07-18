#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8.FLU')

displayIsovalues()

displayIsovalues()

cleanInvalidPaths()

PathStraightLine2PTS(name='Path_5',
                     pathDiscretization=IntervalPathDiscretization(intervalNumber=100),
                     regionFace='MAGNET_1',
                     color=Color['White'],
                     visibility=Visibility['VISIBLE'],
                     startPoint=PathPoint(coordSys=CoordSys['ROTOR'],
                                          uvw=['13.98', 'atan2d(1.5,14)']),
                     endPoint=PathPoint(coordSys=CoordSys['ROTOR'],
                                        uvw=['32.62', 'atan2d(1.5,32.7)']))


lastInstance = CompoundPath(name='DEMAG_2',
             paths=[Path['PATH_5']],
             mechanicalSet=MechanicalSet['ROTOR'],
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

cleanInvalidPaths()

PathStraightLine2PTS(name='PATH_6',
                     pathDiscretization=IntervalPathDiscretization(intervalNumber=100),
                     regionFace='MAGNET_1',
                     color=Color['White'],
                     visibility=Visibility['VISIBLE'],
                     startPoint=PathPoint(coordSys=CoordSys['ROTOR'],
                                          uvw=['13.98', 'atan2d(-1.5,14)']),
                     endPoint=PathPoint(coordSys=CoordSys['ROTOR'],
                                        uvw=['32.65', 'atan2d(-1.5,32.7)']))


lastInstance = CompoundPath(name='DEMAG_4',
             paths=[Path['PATH_6']],
             mechanicalSet=MechanicalSet['ROTOR'],
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

cleanInvalidPaths()

saveProject()

SpatialCurve(name='Demag1',
             compoundPath=CompoundPath['DEMAG_1'],
             formula=['B*N'])

SpatialCurve(name='Demag2',
             compoundPath=CompoundPath['DEMAG_2'],
             formula=['B*N'])

SpatialCurve(name='demag3',
             compoundPath=CompoundPath['DEMAG_3'],
             formula=['B*N'])

SpatialCurve(name='demag4',
             compoundPath=CompoundPath['DEMAG_4'],
             formula=['B*N'])

SpatialCurve(name='demag5',
             compoundPath=CompoundPath['DEMAG_5'],
             formula=['B*N'])

lastInstance = Grid2DRectangularXY(name='Grid2D_1',
                    coordSys=CoordSys['ROTOR'],
                    visibility=Visibility['VISIBLE'],
                    color=Color['Turquoise'],
                    origin=['0',
                            '0'],
                    alongX=['10',
                            '10',
                            '10'],
                    alongY=['10',
                            '10',
                            '10'],
                    mechanicalSet=MechanicalSet['ROTOR'])

Grid2D['GRID2D_1'].origin=['0',
                           '10']


startMacroTransaction()
Grid2D['GRID2D_1'] = Grid2DAnnular(name='GRID2D_1',
                                   coordSys=CoordSys['ROTOR'],
                                   visibility=Visibility['VISIBLE'],
                                   color=Color['Turquoise'],
                                   origin=['0',
                                           '0'],
                                   radius=['10',
                                           '15',
                                           '10'],
                                   theta=['20',
                                          '25',
                                          '5'],
                                   mechanicalSet=MechanicalSet['ROTOR'])
endMacroTransaction()

Grid2DAnnular['GRID2D_1'].setVisible()

Grid2D['GRID2D_1'].color=Color['Brown']


Grid2D['GRID2D_1'].origin=['0',
                           '10']


Grid2DAnnular['GRID2D_1'].delete()
ParametrizedSpatialPathCurve3D(name='ParametrizedSpatialPathCurve3D_1',
                               compoundPath=CompoundPath['DEMAG_1'],
                               evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                                           currentValue=0.0),
                                                                         SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                                           currentValue=0.0),
                                                                         SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                                           currentValue=600.0),
                                                                         SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                               limitMin=0.0,
                                                                                               limitMax=0.03)]),
                               formula=['B*N'])

selectCurrentStep(activeScenario=Scenario['TEST_DEFLUX_2000RPM'],
                  parameterValue=['CURRENT=11.3',
                                  'POS_INI=-37.7',
                                  'SPEED=2000.0',
                                  'TIME=0.0'])

ParametrizedSpatialPathCurve3D(name='ParametrizedSpatialPathCurve3D_2',
                               compoundPath=CompoundPath['DEMAG_1'],
                               evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                                           currentValue=11.3),
                                                                         SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                                           currentValue=-37.7),
                                                                         SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                                           currentValue=2000.0),
                                                                         SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                               limitMin=0.0,
                                                                                               limitMax=0.001)]),
                               formula=['B*N'])

result = PointPropagated[428].computePointDistance(point=[Point[438]])

saveProject()

closeProject()

exit()
