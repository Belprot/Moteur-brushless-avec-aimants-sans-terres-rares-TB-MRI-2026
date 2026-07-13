#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\mot_spoke_v6.5.3.FLU\persistent\Jython_log\Project_PyFlux_Log_23.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Sun Jul 12 18:41:16 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

displayIsolines()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['RFB1'].expression='0.1'


ParameterGeom['RFB1'].expression='2'


ParameterGeom['RFB1'].expression='5'


ParameterGeom['RFB1'].expression='7'


ParameterGeom['RFB2'].expression='1'


ParameterGeom['RFB2'].expression='0.1'


ParameterGeom['RFB2'].expression='0.01'


ParameterGeom['RFB2'].name='RFB2 : ATTENTION FAIBLE CAR SUPPRIME'


ParameterGeom['RL4'].expression='19'


ParameterGeom['RL4'].expression='10'


ParameterGeom['RL4'].expression='19'


ParameterGeom['R_D_I'].expression='21'


ParameterGeom['R_D_I'].expression='22'


ParameterGeom['R_D_I'].expression='23'


ParameterGeom['R_D_I'].expression='21'


saveProject()

saveProject()

ParameterGeom['RE1'].expression='3'


saveProject()

meshDomain()

#! Sun Jul 12 22:59:08 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

saveProjectAs('mot_spoke_v6.7.1.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

TransfRotation3AnglesPivotCoord['TRS_ROTOR_3'].deleteForce()
FaceAutomatic[7,67,65,64,68].delete()
FaceAutomatic[66].delete()
LineSegment[342,279,280,343,284,324,322].delete()
ParameterGeom['RE2'].expression='5'


ParameterGeom['RE3'].expression='5'


lastInstance = ParameterGeom(name='RE5',
              expression='5.5')

lastInstance = ParameterGeom(name='RE6',
              expression='0.5')

ParameterGeom['RL1'].expression='1'


lastInstance = ParameterGeom(name='RL5',
              expression='5')

lastInstance = ParameterGeom(name='RL6',
              expression='10')

lastInstance = ParameterGeom(name='RL7',
              expression='15')

lastInstance = ParameterGeom(name='RL8',
              expression='0.7')

lastInstance = ParameterGeom(name='RL9',
              expression='0.5')

lastInstance = ParameterGeom(name='RX1',
              expression='3')

lastInstance = ParameterGeom(name='RX2',
              expression='6')

lastInstance = ParameterGeom(name='RX3',
              expression='9')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-RL9',
                      'BETA_DEG/2-RX1'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-RL9',
                      'BETA_DEG/2-RX1-RE6'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-RL9',
                      'BETA_DEG/2-RX2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-RL9',
                      'BETA_DEG/2-RX2-RE6'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-RL9',
                      'BETA_DEG/2-RX3'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-RL9',
                      'BETA_DEG/2-RX3-RE6'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-RL9',
                      '-BETA_DEG/2+RX3+RE6'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-RL9',
                      '-BETA_DEG/2+RX3'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-RL9',
                      '-BETA_DEG/2+RX2+RE6'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-RL9',
                      '-BETA_DEG/2+RX2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-RL9',
                      '-BETA_DEG/2+RX1+RE6'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-RL9',
                      '-BETA_DEG/2+RX1'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['(R_D_O/2-RL7-RL8)/Cosd((Atan2d(RE2/2,R_D_O/2-RL7-RL8)))',
                      'Atan2d(RE5/2,R_D_O/2-RL7-RL8)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['(R_D_O/2-RL7)/Cosd((Atan2d(RE2/2,R_D_O/2-RL7)))',
                      'Atan2d(RE5/2,R_D_O/2-RL7)'],
                 nature=Nature['STANDARD'])

saveProject()

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['(R_D_O/2-RL7-RL8)/Cosd((Atan2d(RE2/2,R_D_O/2-RL7-RL8)))',
                      '-Atan2d(RE5/2,R_D_O/2-RL7-RL8)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['(R_D_O/2-RL7)/Cosd((Atan2d(RE2/2,R_D_O/2-RL7)))',
                      '-Atan2d(RE5/2,R_D_O/2-RL7)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['(R_D_O/2-RL6-RL8)/Cosd((Atan2d(RE2/2,R_D_O/2-RL6-RL8)))',
                      'Atan2d(RE5/2,R_D_O/2-RL6-RL8)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['(R_D_O/2-RL6)/Cosd((Atan2d(RE2/2,R_D_O/2-RL6)))',
                      'Atan2d(RE5/2,R_D_O/2-RL6)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['(R_D_O/2-RL6-RL8)/Cosd((Atan2d(RE2/2,R_D_O/2-RL6-RL8)))',
                      '-Atan2d(RE5/2,R_D_O/2-RL6-RL8)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['(R_D_O/2-RL6)/Cosd((Atan2d(RE2/2,R_D_O/2-RL6)))',
                      '-Atan2d(RE5/2,R_D_O/2-RL6)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['(R_D_O/2-RL5-RL8)/Cosd((Atan2d(RE2/2,R_D_O/2-RL5-RL8)))',
                      'Atan2d(RE5/2,R_D_O/2-RL5-RL8)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['(R_D_O/2-RL5)/Cosd((Atan2d(RE2/2,R_D_O/2-RL5)))',
                      'Atan2d(RE5/2,R_D_O/2-RL5)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['(R_D_O/2-RL5)/Cosd((Atan2d(RE2/2,R_D_O/2-RL5)))',
                      '-Atan2d(RE5/2,R_D_O/2-RL5)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['(R_D_O/2-RL5-RL8)/Cosd((Atan2d(RE2/2,R_D_O/2-RL5-RL8)))',
                      '-Atan2d(RE5/2,R_D_O/2-RL5-RL8)'],
                 nature=Nature['STANDARD'])

saveProject()

PointCoordinates[286].delete()
PointCoordinates[262,268,287,263].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[300],
                      Point[288]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[301],
                      Point[289]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[290],
                      Point[304]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[305],
                      Point[291]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[308],
                      Point[292]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[309],
                      Point[293]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[300],
                      Point[301]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[304],
                      Point[305]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[308],
                      Point[309]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[293],
                      Point[292]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[291],
                      Point[290]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[289],
                      Point[288]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[294],
                      Point[295]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[296],
                      Point[297]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[298],
                      Point[299]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[299],
                      Point[302]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[302],
                      Point[303]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[303],
                      Point[298]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[306],
                      Point[297]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[296],
                      Point[307]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[306],
                      Point[307]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[311],
                      Point[310]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[311],
                      Point[295]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[294],
                      Point[310]],
            nature=Nature['STANDARD'])

saveProject()

saveProject()

