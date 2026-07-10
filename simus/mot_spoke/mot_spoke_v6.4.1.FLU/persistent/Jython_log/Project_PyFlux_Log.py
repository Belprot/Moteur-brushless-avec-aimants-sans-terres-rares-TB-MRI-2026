#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\mot_spoke_v6.4.FLU\persistent\Jython_log\Project_PyFlux_Log_21.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Fri Jul 10 13:32:43 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.4.FLU')

displayIsovalues()

displayIsolines()

displayIsolines()

displayIsovalues()

saveProjectAs('mot_spoke_v6.4.1.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

TransfRotation3AnglesPivotCoord['TRS_ROTOR_1'].deleteForce()
FaceAutomatic[66].delete()
FaceAutomatic[8,64,69,65,70,68,67].delete()
PointCoordinates[276].delete()
PointCoordinates[276].deleteForce()
PointCoordinates[272].deleteForce()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[268],
                      Point[265]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[264],
                      Point[269]],
            nature=Nature['STANDARD'])

ParameterGeom['OFST_A'].expression='2'


ParameterGeom['SP_1'].expression='2'


ParameterGeom['SP_1'].expression='1'


FaceAutomatic[71].delete()
ParameterGeom['R_CORE_LEN'].expression='30'


ParameterGeom['R_CORE_LEN'].expression='25'


ParameterGeom['R_CORE_LEN'].name='R_CORE_LEN : epaisseur tot rotor'


ParameterGeom['R_BEG_GAP'].expression='4'


ParameterGeom['R_BEG_GAP'].expression='5'


ParameterGeom['R_BEG_GAP'].name='R_MAG_GAP1 : gap vers l\'interieur'


ParameterGeom['R_TIP_GAP'].expression='6'


ParameterGeom['R_TIP_GAP'].name='R_GAP_MAG2'


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_I/2',
                      '0'],
                 nature=Nature['STANDARD'])

Point[270].uvw=['R_D_I',
                '0',
                '0']


ParameterGeom['R_D_I'].expression='(R_D_O/2-R_CORE_LEN)*2'


Point[270].uvw=['R_D_I/2+OFST_A',
                '0',
                '0']


lastInstance = ParameterGeom(name='SP_5',
              expression='2')

LineSegment[330].delete()
LineArcPivotCoord[285].delete()
LineSegment[331].delete()
LineArcPivotCoord[342].delete()
PointCoordinates[270].delete()
lastInstance = ParameterGeom(name='SP_6',
              expression='3')

Point[268].uvw=['R_D_I/2+SP_6',
                'Atan2d(R_MAG_GAP1/2,R_MAG_BEG-OFST_A)',
                '0']


lastInstance = ParameterGeom(name='SP_7',
              expression='2')

Point[246].uvw=['R_D_O-SP_7',
                'Atan2d(MAG_TH_A/2,R_D_O/2-R_TIP_DEP+SP_1)',
                '0']


Point[246].uvw=['R_D_O/2-SP_7',
                'Atan2d(MAG_TH_A/2,R_D_O/2-R_TIP_DEP+SP_1)',
                '0']


result = PointCoordinates[243].computePointDistance(point=[Point[246]])

ParameterGeom['SP_7'].expression='1.5'


lastInstance = PointCoordinates(color=Color['Pink_Dark'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-SP_7',
                      'BETA_DEG/2'],
                 nature=Nature['STANDARD'],
                 mesh=MeshPoint['MAGNET'])

result = PointCoordinates[270].computePointDistance(point=[Point[247]])

PointCoordinates[270].delete()
Point[261].uvw=['R_D_O/2-SP_7',
                '-Atan2d(MAG_TH_A/2,R_D_O/2-R_TIP_DEP+SP_1)',
                '0']


Point[261].uvw=['R_D_O/2-SP_7',
                'Asind((MAG_TH_A/2)/(R_D_O/2-SP_7))',
                '0']


Point[261].uvw=['R_D_O/2-SP_7',
                '-Asind((MAG_TH_A/2)/(R_D_O/2-SP_7))',
                '0']


Point[246].uvw=['R_D_O/2-SP_7',
                'Asind((MAG_TH_A/2)/(R_D_O/2-SP_7))',
                '0']


Point[263].uvw=['R_D_O/2-SP_7-SP_1',
                '-Atan2d(MAG_TH_A/2,R_D_O/2-R_TIP_DEP)',
                '0']


Point[262].uvw=['R_D_O/2-SP_7-SP_1',
                'Atan2d(MAG_TH_A/2,R_D_O/2-R_TIP_DEP)',
                '0']


Point[262].uvw=['R_D_O/2-SP_7-SP_1',
                'Asind((MAG_TH_A/2)/(R_D_O/2-SP_7-SP_1))',
                '0']


Point[263].uvw=['R_D_O/2-SP_7-SP_1',
                '-Asind((MAG_TH_A/2)/(R_D_O/2-SP_7-SP_1))',
                '0']


Point[264].uvw=['R_D_O/2-SP_7-SP_1-MAG_LEN',
                '-Asind((MAG_TH_A/2)/(R_D_O/2-SP_7-SP_1-MAG_LEN))',
                '0']


Point[265].uvw=['R_D_O/2-SP_7-SP_1-MAG_LEN',
                'Asind((MAG_TH_A/2)/(R_D_O/2-SP_7-SP_1-MAG_LEN))',
                '0']


Point[275].uvw=['R_D_O-SP_7-SP_1-MAG_LEN',
                '-BETA_DEG/2',
                '0']


Point[275].uvw=['R_D_O/2-SP_7-SP_1-MAG_LEN',
                '-BETA_DEG/2',
                '0']


Point[275].uvw=['R_D_O/2-SP_7-SP_1-MAG_LEN-SP_5',
                '-BETA_DEG/2',
                '0']


Point[274].uvw=['R_D_O/2-SP_7-SP_1-MAG_LEN-SP_5',
                'BETA_DEG/2',
                '0']


Point[268].uvw=['R_D_O/2-SP_7-SP_1-MAG_LEN-SP_5',
                'Atan2d(R_MAG_GAP1/2,R_MAG_BEG-OFST_A)',
                '0']


Point[269].uvw=['R_D_O/2-SP_7-SP_1-MAG_LEN-SP_5',
                '-Atan2d(R_MAG_GAP1/2,R_MAG_BEG-OFST_A)',
                '0']


Point[268].uvw=['R_D_O/2-SP_7-SP_1-MAG_LEN-SP_5',
                'Asind((MAG_TH_A/2)/(R_D_O/2-SP_7-SP_1-MAG_LEN-SP_5))',
                '0']


Point[268].uvw=['R_D_O/2-SP_7-SP_1-MAG_LEN-SP_5',
                'Asind((R_MAG_BEG/2)/(R_D_O/2-SP_7-SP_1-MAG_LEN-SP_5))',
                '0']


Point[268].uvw=['R_D_O/2-SP_7-SP_1-MAG_LEN-SP_5',
                'Asind((R_MAG_GAP1/2)/(R_D_O/2-SP_7-SP_1-MAG_LEN-SP_5))',
                '0']


Point[269].uvw=['R_D_O/2-SP_7-SP_1-MAG_LEN-SP_5',
                '-Asind((R_MAG_GAP1/2)/(R_D_O/2-SP_7-SP_1-MAG_LEN-SP_5))',
                '0']


LineArcPivotCoord[278].delete()
Point[244].uvw=['R_D_O/2-SP_7-SP_1-MAG_LEN-SP_5-SP_6',
                'BETA_DEG/2',
                '0']


Point[241].uvw=['R_D_O/2-SP_7-SP_1-MAG_LEN-SP_5-SP_6',
                '-BETA_DEG/2',
                '0']


saveProject()

lastInstance = PointCoordinates(color=Color['Pink_Dark'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-SP_7-SP_1-MAG_LEN',
                      'Asind((R_MAG_GAP1/2)/(R_D_O/2-SP_7-SP_1-MAG_LEN-SP_5))'],
                 nature=Nature['STANDARD'],
                 mesh=MeshPoint['MAGNET'])

saveProject()

