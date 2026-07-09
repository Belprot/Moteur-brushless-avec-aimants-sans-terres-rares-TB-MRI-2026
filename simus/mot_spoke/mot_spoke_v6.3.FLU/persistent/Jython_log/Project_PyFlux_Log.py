#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\mot_spoke_v6.3.FLU\persistent\Jython_log\Project_PyFlux_Log_19.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

saveProjectAs('mot_spoke_v6.3.FLU')

displayArrows()

saveProject()

Scenario['600RPM_5_65A'].deleteAllResults()

deleteMesh()

lastInstance = TransfRotation3AnglesPivotCoord(name='TRSROT_A',
                                coordSys=CoordSys['STATOR'],
                                pivotCoord=['0',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='BETA_DEG'))

lastInstance = TransfRotation3AnglesPivotCoord(name='TRSROT_C',
                                coordSys=CoordSys['STATOR'],
                                pivotCoord=['0',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='BETA_DEG'))

lastInstance = TransfRotation3AnglesPivotCoord(name='TRSROT_D',
                                coordSys=CoordSys['STATOR'],
                                pivotCoord=['0',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='BETA_DEG'))

TransfRotation3AnglesPivotCoord['TRSROT_B'].deleteForce()
ParameterGeom['MAG_THIC_A'].expression='6'


ParameterGeom['MAG_THIC_B'].expression='6'


ParameterGeom['MAG_THIC_B'].expression='5'


lastInstance = ParameterGeom(name='FLUX_BAR_LEN',
              expression='5')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))+FLUX_BAR_LEN',
                      'BETA_DEG/2'],
                 nature=Nature['STANDARD'])

Point[272].color=Color['Pink_Dark']


lastInstance = ParameterGeom(name='FLUX_BAR_THI',
              expression='2')

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[272],
                      Point[265]],
            nature=Nature['STANDARD'])

LineSegment[333].delete()
LineSegment[333].deleteForce()
LineSegment[334].delete()
LineSegment[334].deleteForce()
LineArcPivotCoord[332,285].deleteForce()
LineArcPivotCoord[331].delete()
buildFaces()

LineSegment[330].delete()
LineSegment[330].deleteForce()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[366],
                      Point[272]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[272],
                      Point[247]],
            nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))+FLUX_BAR_LEN',
                      '-BETA_DEG/2'],
                 nature=Nature['STANDARD'])

Point[273].color=Color['Pink_Dark']


lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[264],
                      Point[273]],
            nature=Nature['STANDARD'])

buildFaces()

LineSegment[329].deleteForce()
saveProject()

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[365],
                      Point[273]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[248],
                      Point[273]],
            nature=Nature['STANDARD'])

LineSegment[338].delete()
LineSegment[338].deleteForce()
LineSegment[339].delete()
buildFaces()

saveProject()

saveProject()

