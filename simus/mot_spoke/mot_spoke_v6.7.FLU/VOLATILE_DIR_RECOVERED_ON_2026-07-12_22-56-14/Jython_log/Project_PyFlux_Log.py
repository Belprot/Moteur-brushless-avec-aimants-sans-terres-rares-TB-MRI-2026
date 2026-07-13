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

Scenario['600RPM_11_3A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['600RPM_11_3A'],
                  parameterValue=['CURRENT=11.3',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.0'])

displayIsovalues()

RegionFace[ALL].setInvisible()

RegionFace['MAGNET_1','MAGNET_10','MAGNET_2','MAGNET_3','MAGNET_4','MAGNET_5','MAGNET_6'].setVisible()

RegionFace['STATOR_IRON'].setInvisible()

RegionFace['STATOR_IRON'].setInvisible()

FaceAutomatic[93,94,46,34,23,24,35,47,25,58,13,57,12,6,14,59,36,48,26,37,27,49,60,15,16,61,50,38,28,39,62,17,51,29,40,63,18,52,30,41,19,2,4,1,3,42,31,43,21,32,44,22,33,45,56,11,55,10,54,9,20,53,5].setInvisible()

FaceAutomatic[93,94,46,34,23,24,35,47,25,58,13,57,12,6,14,59,36,48,26,37,27,49,60,15,16,61,50,38,28,39,62,17,51,29,40,63,18,52,30,41,19,2,4,1,3,42,31,43,21,32,44,22,33,45,56,11,55,10,54,9,20,53,5,145].setInvisible()

RegionFace['MAGNET_5'].setInvisible()

RegionFace['STATOR_IRON'].setVisible()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_spoke_ferrites\variante_1\variante_spoke_1.png',width=1500,height=1500)
saveProjectAs('mot_spoke_v6.7.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

TransfRotation3AnglesPivotCoord['TRS_ROTOR_3'].deleteForce()
FaceAutomatic[7,64,68,65,66].delete()
FaceAutomatic[67].delete()
PointCoordinates[262].delete()
LineSegment[342].delete()
LineSegment[279].delete()
LineSegment[280].delete()
LineSegment[343].delete()
LineSegment[284].delete()
LineSegment[322].delete()
LineSegment[324].delete()
PointCoordinates[262].delete()
PointCoordinates[268].delete()
PointCoordinates[263].delete()
PointCoordinates[286].delete()
PointCoordinates[287].delete()
PointCoordinates[245].delete()
Point[246].uvw=['(R_D_O/2-RL1)/Cosd((Atan2d(RE2/2,R_D_O/2-RL1)))',
                'Atan2d(RE2/2,R_D_O/2-RL1)',
                '0']


Point[261].uvw=['(R_D_O/2-RL1)/Cosd((Atan2d(RE2/2,R_D_O/2-RL1)))',
                '-Atan2d(RE2/2,R_D_O/2-RL1)',
                '0']


PointCoordinates[269].delete()
ParameterGeom['RL1'].expression='1'


ParameterGeom['RE2'].expression='5'


ParameterGeom['RE3'].expression='5'


lastInstance = ParameterGeom(name='RL5',
              expression='10')

lastInstance = ParameterGeom(name='RL6',
              expression='15')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['(R_D_O/2-RL5)/Cosd((Atan2d(RE2/2,R_D_O/2-RL5)))',
                      'Atan2d(RE2/2,R_D_O/2-RL5)'],
                 nature=Nature['STANDARD'])

lastInstance = ParameterGeom(name='RE5',
              expression='6')

Point[262].uvw=['(R_D_O/2-RL5)/Cosd((Atan2d(RE2/2,R_D_O/2-RL5)))',
                'Atan2d(RE5/2,R_D_O/2-RL5)',
                '0']


lastInstance = ParameterGeom(name='RL8',
              expression='2')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['(R_D_O/2-RL5-RL8)/Cosd((Atan2d(RE2/2,R_D_O/2-RL5-RL8)))',
                      'Atan2d(RE5/2,R_D_O/2-RL5)'],
                 nature=Nature['STANDARD'])

ParameterGeom['RL8'].expression='1'


Point[263].uvw=['(R_D_O/2-RL5-RL8)/Cosd((Atan2d(RE2/2,R_D_O/2-RL5-RL8)))',
                'Atan2d(RE5/2,R_D_O/2-RL5-RL8)',
                '0']


lastInstance = ParameterGeom(name='RL9',
              expression='1')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-RL9',
                      'Atan2d(RE5/2,R_D_O/2-RL5-RL8)'],
                 nature=Nature['STANDARD'])

Point[268].uvw=['R_D_O/2-RL9',
                'BETA_DEG/2',
                '0']


result = PointCoordinates[268].computePointDistance(point=[Point[247]])

Point[268].uvw=['R_D_O/2-RL9',
                'BETA_DEG/2+5',
                '0']


Point[268].uvw=['R_D_O/2-RL9',
                'BETA_DEG/2-5',
                '0']


Point[268].uvw=['R_D_O/2-RL9',
                'BETA_DEG/2-8',
                '0']


Point[268].uvw=['R_D_O/2-RL9',
                'BETA_DEG/2-9',
                '0']


Point[268].uvw=['R_D_O/2-RL9',
                'BETA_DEG/2-10',
                '0']


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-RL9',
                      'BETA_DEG/2-11'],
                 nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[263],
                      Point[268]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[262],
                      Point[269]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[263],
                      Point[262]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[268],
                      Point[269]],
            nature=Nature['STANDARD'])

ParameterGeom['RL9'].expression='0.5'


ParameterGeom['RL5'].expression='9'


ParameterGeom['RL5'].expression='8'


ParameterGeom['RL5'].expression='7'


ParameterGeom['RE5'].expression='5'


ParameterGeom['RE5'].expression='5.5'


Point[269].uvw=['R_D_O/2-RL9',
                'BETA_DEG/2-10.5',
                '0']


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['(R_D_O/2-RL5-RL8)/Cosd((Atan2d(RE2/2,R_D_O/2-RL5-RL8)))',
                      '-Atan2d(RE5/2,R_D_O/2-RL5-RL8)'],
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
                 uvw=['R_D_O/2-RL9',
                      'BETA_DEG/2+10'],
                 nature=Nature['STANDARD'])

Point[288].uvw=['R_D_O/2-RL9',
                '-BETA_DEG/2+10',
                '0']


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-RL9',
                      '-BETA_DEG/2-10'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-RL9',
                      '-BETA_DEG/2-10.5'],
                 nature=Nature['STANDARD'])

PointCoordinates[289].delete()
Point[290].uvw=['R_D_O/2-RL9',
                '-BETA_DEG/2+10.5',
                '0']


lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[286],
                      Point[287]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[287],
                      Point[290]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[286],
                      Point[288]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[290],
                      Point[288]],
            nature=Nature['STANDARD'])

saveProject()

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['(R_D_O/2-RL6-RL8)/Cosd((Atan2d(RE2/2,R_D_O/2-RL6-RL8)))',
                      '-BETA_DEG/2+10.5'],
                 nature=Nature['STANDARD'])

PointCoordinates[289].delete()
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
                 uvw=['(R_D_O/2-RL6)/Cosd((Atan2d(RE2/2,R_D_O/2-RL6)))',
                      '-Atan2d(RE5/2,R_D_O/2+RL6)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['(R_D_O/2-RL6)/Cosd((Atan2d(RE2/2,R_D_O/2-RL6)))',
                      '-Atan2d(RE5/2,R_D_O/2-RL6)'],
                 nature=Nature['STANDARD'])

PointCoordinates[292].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['(R_D_O/2-RL6-RL8)/Cosd((Atan2d(RE2/2,R_D_O/2-RL6-RL8)))',
                      '-Atan2d(RE5/2,R_D_O/2-RL6-RL8)'],
                 nature=Nature['STANDARD'])

saveProject()

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-RL9',
                      'BETA_DEG/2-6'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-RL9',
                      '-BETA_DEG/2+6'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-RL9',
                      '-BETA_DEG/2+6.5'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-RL9',
                      'BETA_DEG/2-6.5'],
                 nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[289],
                      Point[294]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[289],
                      Point[291]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[297],
                      Point[291]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[294],
                      Point[297]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[296],
                      Point[295]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[295],
                      Point[292]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[292],
                      Point[293]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[293],
                      Point[296]],
            nature=Nature['STANDARD'])

saveProject()

saveProject()

lastInstance = ParameterGeom(name='RL7',
              expression='12')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['(R_D_O/2-RL7-RL8)/Cosd((Atan2d(RE2/2,R_D_O/2-RL7-RL8)))',
                      'BETA_DEG/2-6.5'],
                 nature=Nature['STANDARD'])

Point[298].uvw=['(R_D_O/2-RL7-RL8)/Cosd((Atan2d(RE2/2,R_D_O/2-RL7-RL8)))',
                'Atan2d(RE5/2,R_D_O/2-RL6-RL8)',
                '0']


Point[298].uvw=['(R_D_O/2-RL7-RL8)/Cosd((Atan2d(RE2/2,R_D_O/2-RL7-RL8)))',
                'Atan2d(RE5/2,R_D_O/2-RL7-RL8)',
                '0']


ParameterGeom['RL7'].expression='18'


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
                      'Atan2d(RE5/2,R_D_O/2-RL7)'],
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
                 uvw=['R_D_O/2-RL9',
                      'BETA_DEG/2-4'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-RL9',
                      '-BETA_DEG/2+4'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-RL9',
                      '-BETA_DEG/2+4.5'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-RL9',
                      'BETA_DEG/2-4.5'],
                 nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[298],
                      Point[302]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[300],
                      Point[305]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[298],
                      Point[300]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[302],
                      Point[305]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[301],
                      Point[304]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[303],
                      Point[304]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[303],
                      Point[299]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[299],
                      Point[301]],
            nature=Nature['STANDARD'])

ParameterGeom['RL6'].expression='12'


Point[302].uvw=['R_D_O/2-RL9',
                'BETA_DEG/2-3',
                '0']


Point[305].uvw=['R_D_O/2-RL9',
                'BETA_DEG/2-3.5',
                '0']


Point[304].uvw=['R_D_O/2-RL9',
                '-BETA_DEG/2+3.5',
                '0']


Point[303].uvw=['R_D_O/2-RL9',
                '-BETA_DEG/2+3',
                '0']


saveProject()

Point[268].uvw=['R_D_O/2-RL9',
                'BETA_DEG/2-11',
                '0']


Point[268].uvw=['R_D_O/2-RL9',
                'BETA_DEG/2-9',
                '0']


Point[269].uvw=['R_D_O/2-RL9',
                'BETA_DEG/2-9.5',
                '0']


Point[288].uvw=['R_D_O/2-RL9',
                '-BETA_DEG/2+9',
                '0']


Point[290].uvw=['R_D_O/2-RL9',
                '-BETA_DEG/2+9.5',
                '0']


saveProject()

startMacroTransaction()
PointCoordinates[302,305,294,297,268,269,262,263,291,289,298,300,301,299,292,293,286,287,288,296,295,304,303,290].color=Color['Pink_Dark']

PointCoordinates[302,305,294,297,268,269,262,263,291,289,298,300,301,299,292,293,286,287,288,296,295,304,303,290].mesh=MeshPoint['MAGNET']

endMacroTransaction()

lastInstance = ParameterGeom(name='RX1',
              expression='3')

lastInstance = ParameterGeom(name='RX2',
              expression='6')

lastInstance = ParameterGeom(name='RX3',
              expression='9')

Point[269].uvw=['R_D_O/2-RL9',
                'BETA_DEG/2-RX3-0.5',
                '0']


Point[268].uvw=['R_D_O/2-RL9',
                'BETA_DEG/2-RX3',
                '0']


Point[297].uvw=['R_D_O/2-RL9',
                'BETA_DEG/2-RX2-0.5',
                '0']


Point[294].uvw=['R_D_O/2-RL9',
                'BETA_DEG/2-RX2',
                '0']


Point[305].uvw=['R_D_O/2-RL9',
                'BETA_DEG/2-RX1-0.5',
                '0']


Point[302].uvw=['R_D_O/2-RL9',
                'BETA_DEG/2-RX1',
                '0']


Point[290].uvw=['R_D_O/2-RL9',
                '-BETA_DEG/2+RX3+0.5',
                '0']


Point[288].uvw=['R_D_O/2-RL9',
                '-BETA_DEG/2+RX3',
                '0']


Point[295].uvw=['R_D_O/2-RL9',
                '-BETA_DEG/2+RX2',
                '0']


Point[296].uvw=['R_D_O/2-RL9',
                '-BETA_DEG/2+RX2+0.5',
                '0']


Point[304].uvw=['R_D_O/2-RL9',
                '-BETA_DEG/2+RX1+0.5',
                '0']


Point[303].uvw=['R_D_O/2-RL9',
                '-BETA_DEG/2+RX1',
                '0']


saveProject()

lastInstance = ParameterGeom(name='RE6',
              expression='0.5')

Point[305].uvw=['R_D_O/2-RL9',
                'BETA_DEG/2-RX1-RE6',
                '0']


Point[297].uvw=['R_D_O/2-RL9',
                'BETA_DEG/2-RX2-RE6',
                '0']


Point[269].uvw=['R_D_O/2-RL9',
                'BETA_DEG/2-RX3-RE6',
                '0']


Point[290].uvw=['R_D_O/2-RL9',
                '-BETA_DEG/2+RX3+RE6',
                '0']


Point[296].uvw=['R_D_O/2-RL9',
                '-BETA_DEG/2+RX2+RE6',
                '0']


Point[304].uvw=['R_D_O/2-RL9',
                '-BETA_DEG/2+RX1+RE6',
                '0']


saveProject()

ParameterGeom['RL8'].expression='0.5'


ParameterGeom['RL8'].expression='0.7'


saveProject()

ParameterGeom['RL5'].expression='5'


ParameterGeom['RL6'].expression='10'


ParameterGeom['RL7'].expression='15'


saveProject()

