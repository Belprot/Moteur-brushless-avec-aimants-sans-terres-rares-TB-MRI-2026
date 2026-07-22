#! Flux2D 25.0
#! Fri Jul 10 18:59:51 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.4.FLU')

saveProjectAs('mot_spoke_v6.5.2.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

TransfRotation3AnglesPivotCoord['TRS_ROTOR_1'].deleteForce()
FaceAutomatic[8,69,64,66,68,67,71,70,65].delete()
LineSegment[335].delete()
LineSegment[337].delete()
ParameterGeom['MAG_TH_A'].expression='8'


ParameterGeom['MAG_TH_B'].expression='8'


ParameterGeom['R_TIP_DEP'].expression='1'


ParameterGeom['R_TIP_DEP'].expression='3'


result = PointCoordinates[246].computePointDistance(point=[Point[243]])

ParameterGeom['R_TIP_DEP'].name='R_1'


ParameterGeom['R_TIP_GAP'].expression='1'


ParameterGeom['R_TIP_GAP'].name='R_E1'


ParameterGeom['R_E1'].expression='5'


ParameterGeom['R_1'].name='R_L1'


lastInstance = ParameterGeom(name='R_L2',
              expression='1')

saveProject()

#! Sun Jul 12 15:30:18 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.2.FLU')

LineSegment[279].delete()
LineArcPivotCoord[278].delete()
LineSegment[280].delete()
LineArcPivotCoord[342].delete()
LineArcPivotCoord[285].delete()
ParameterGeom['R_CORE_LEN'].delete()
PointCoordinates[244].delete()
PointCoordinates[269].delete()
PointCoordinates[241].delete()
ParameterGeom['R_CORE_LEN'].delete()
ParameterGeom['R_CORE_LEN'].deleteForce()
PointCoordinates[268].delete()
result = checkGeometry()

lastInstance = ParameterGeom(name='R_D_I',
              expression='20')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_I/2',
                      '0'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_I/2',
                      '-180'],
                 nature=Nature['STANDARD'])

PointCoordinates[244].delete()
ParameterGeom['R_L2'].expression='2'


ParameterGeom['R_L2'].expression='1'


ParameterGeom['R_L2'].delete()
ParameterGeom['SP_1'].name='R_L2'


ParameterGeom['R_L2'].expression='0.5'


lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[241],
                      Point[266]],
            nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2',
                      '0'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-R_L1',
                      '0'],
                 nature=Nature['STANDARD'])

LineSegment[324].delete()
LineSegment[322].delete()
LineSegment[323].delete()
LineSegment[325].delete()
LineSegment[334].delete()
LineSegment[333].delete()
Point[246].uvw=['(R_D_O/2-R_L1+R_L2)/Cosd((Atan2d(MAG_TH_A/2,R_D_O/2-R_L1-R_L2)))',
                'Atan2d(MAG_TH_A/2,R_D_O/2-R_L1+R_L2)',
                '0']


Point[246].uvw=['(R_D_O/2-R_L1+R_L2)/Cosd((Atan2d(MAG_TH_A/2,R_D_O/2-R_L1-R_L2)))',
                'Atan2d(MAG_TH_A/2,R_D_O/2-R_L1-R_L2)',
                '0']


Point[246].uvw=['(R_D_O/2-R_L1-R_L2)/Cosd((Atan2d(MAG_TH_A/2,R_D_O/2-R_L1-R_L2)))',
                'Atan2d(MAG_TH_A/2,R_D_O/2-R_L1-R_L2)',
                '0']


Point[261].uvw=['(R_D_O/2-R_L1-R_L2)/Cosd((Atan2d(MAG_TH_A/2,R_D_O/2-R_L1-R_L2)))',
                '-Atan2d(MAG_TH_A/2,R_D_O/2-R_L1-R_L2)',
                '0']


ParameterGeom['R_L1'].expression='2'


lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[262],
                      Point[243]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[263],
                      Point[245]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[261],
                      Point[264]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[262],
                      Point[246]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[246],
                      Point[265]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[261],
                      Point[263]],
            nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Pink_Dark'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-R_L1-R_L2',
                      '0'],
                 nature=Nature['STANDARD'],
                 mesh=MeshPoint['MAGNET'])

ParameterGeom['R_L1'].name='RL1'


ParameterGeom['R_L2'].name='RL2'


ParameterGeom['R_E1'].name='RE1'


ParameterGeom['MAG_TH_A'].name='RE2'


ParameterGeom['MAG_TH_B'].name='RE3'


LineSegment[330].delete()
LineSegment[332].delete()
LineSegment[331].delete()
ParameterGeom['MAG_LEN'].name='RL4'


ParameterGeom['R_MAG_BEG'].expression='R_D_O/2-RL1-RL2-RL4'


result = LineSegment[323].computeLengthLines()

ParameterGeom['R_MAG_BEG'].name='RR1'


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['RR1',
                      '0'],
                 nature=Nature['STANDARD'])

PointCoordinates[276].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_I',
                      'BETA_DEG/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_I/2',
                      '-BETA_DEG/2'],
                 nature=Nature['STANDARD'])

Point[271].uvw=['R_D_I/2',
                'BETA_DEG/2',
                '0']


lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[273],
                            Point[271]],
                  nature=Nature['STANDARD'])

LineSegment[282].delete()
LineSegment[283].delete()
PointCoordinates[274].delete()
PointCoordinates[275].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[283],
                      Point[271]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[279],
                      Point[273]],
            nature=Nature['STANDARD'])

saveProject()

lastInstance = ParameterGeom(name='RL3',
              expression='3')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['RR1-RL3',
                      '0'],
                 nature=Nature['STANDARD'])

saveProject()

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['RR1-RL3',
                      'Asind((RE3/2)/(RR1-RL3))'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['RR1-RL3',
                      '-Asind((RE3/2)/(RR1-RL3))'],
                 nature=Nature['STANDARD'])

PointCoordinates[272].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[275],
                      Point[265]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[264],
                      Point[276]],
            nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[276],
                            Point[275]],
                  nature=Nature['STANDARD'])

ParameterGeom['RL3'].expression='2'


saveProject()

LineSegment[278].delete()
saveProject()

ParameterGeom['SP_3'].name='RFB1'


ParameterGeom['SP_4'].name='RFB2'


ParameterGeom['SP_2'].delete()
ParameterGeom['ANG_FL_BAR'].name='ANG_FB'


saveProject()

Point[281].uvw=['R_D_O/2-RFB1',
                'BETA_DEG/2-(ANG_FB/2)/(R_D_O/2-RFB1)*RFB2',
                '0']


ParameterGeom['ANG_FB'].expression='45'


Point[280].uvw=['R_D_O/2-RFB1',
                '-BETA_DEG/2+(ANG_FB/2)/(R_D_O/2-RFB1)*RFB2',
                '0']


ParameterGeom['ANG_FB'].expression='90'


Point[280].uvw=['R_D_O/2-RFB1',
                '-BETA_DEG/2+(ANG_FB)/(R_D_O/2-RFB1)*RFB2',
                '0']


Point[281].uvw=['R_D_O/2-RFB1',
                'BETA_DEG/2-(ANG_FB)/(R_D_O/2-RFB1)*RFB2',
                '0']


ParameterGeom['ANG_FB'].expression='45'


lastInstance = ParameterGeom(name='RE4',
              expression='2')

lastInstance = PointCoordinates(color=Color['Pink_Dark'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['RR1/Cosd(Atan2d(RE4/2,RR1))',
                      'Atan2d(RE4/2,RR1)'],
                 nature=Nature['STANDARD'],
                 mesh=MeshPoint['MAGNET'])

lastInstance = PointCoordinates(color=Color['Pink_Dark'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['RR1/Cosd(Atan2d(RE4/2,RR1))',
                      '-Atan2d(RE4/2,RR1)'],
                 nature=Nature['STANDARD'],
                 mesh=MeshPoint['MAGNET'])

lastInstance = PointCoordinates(color=Color['Pink_Dark'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['RR1-RL3',
                      '-Atan2d(RE4/2,RR1)'],
                 nature=Nature['STANDARD'],
                 mesh=MeshPoint['MAGNET'])

lastInstance = PointCoordinates(color=Color['Pink_Dark'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['RR1-RL3',
                      'Atan2d(RE4/2,RR1)'],
                 nature=Nature['STANDARD'],
                 mesh=MeshPoint['MAGNET'])

LineArcPivotCoord[332].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[285],
                      Point[272]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[284],
                      Point[278]],
            nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[276],
                            Point[284]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[285],
                            Point[275]],
                  nature=Nature['STANDARD'])

LineSegment[336].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[265],
                      Point[272]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[278],
                      Point[264]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[272],
                      Point[278]],
            nature=Nature['STANDARD'])

result = LineSegment[337].computeLengthLines()

Point[285].uvw=['RR1-RL3',
                'Atan2d(RE4/2,RR1-RL3)',
                '0']


Point[284].uvw=['RR1-RL3',
                '-Atan2d(RE4/2,RR1-RL3)',
                '0']


saveProject()

