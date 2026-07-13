#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_ref\MSAP_v1.0_A_THICKER_MOT_DEFLUX_A.FLU\persistent\Jython_log\Project_PyFlux_Log_12.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Thu Jul 02 16:28:26 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref/MSAP_v1.0_A_THICKER_MOT_DEFLUX_A.FLU')

saveProjectAs('../mot_spoke/mot_spoke_v1.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

saveProject()

Scenario['ONDULATION_COUPLE_IREF_32_5DEG','PERIODE_ET_DEMI'].delete()
deleteMesh()

FaceAutomatic[73].delete()
FaceAutomatic[84].delete()
FaceAutomatic[74].delete()
FaceAutomatic[75,76,77,78,80,81,79,8].delete()
FaceAutomatic[71,72,65,66,67,68,69,70,82,64].delete()
FaceAutomatic[92].delete()
LinePropagated[331].delete()
LinePropagated[336].delete()
Line[341,346,351,364,356,368,331,336,326,284,282,281,371,323,324,369,328,327,333,338,330,334,343,348,353,340,337,344,361,347,366,350].delete()
Line[279,371,369,374,377,372,380,375,378,383,381,386,384,389,387,392,390,395,393,280].delete()
Line[379,382,332,329,376,325,373,322,370,285,283,349,394,345,391,388,342,339,385,335].delete()
FaceAutomatic[83].delete()
Line[370,283,285,349,394,345,391,388,342].delete()
Line[370,283,285].setVisible()

Line[ALL].setVisible()

LinePropagated[339].delete()
Line[382,385,335,379,329,332,376,373,325,370,322,285,283].delete()
saveProject()

saveProject()

PointPropagated[272,270,304,299,273,301,306,274,277,276,305,308,281,278,280,310,307,282,285,284,288,286,289,309,312,292,290,293,311,314,313,294,264,296,261,263,265,298,295,266,269,300,297,268].delete()
saveProject()

PointCoordinates[245].delete()
PointCoordinates[246].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[244],
                      Point[247]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[241],
                      Point[248]],
            nature=Nature['STANDARD'])

Point[247].uvw=['ROTOR_DIA/2',
                'MAGNET_ANGLE/2',
                '0']


Point[247].uvw=['ROTOR_DIA/2',
                'BETA_DEG/2',
                '0']


Point[248].uvw=['ROTOR_DIA/2+MAGNET_THICK',
                '-BETA_DEG/2',
                '0']


Point[248].uvw=['ROTOR_DIA/2',
                '-BETA_DEG/2',
                '0']


FaceAutomatic[6].delete()
ParameterGeom['ROTOR_DIA'].expression='64'


LineArcPivotCoord[277,278].delete()
ParameterGeom['ROTOR_DIA'].expression='71'


ParameterGeom['ROTOR_CORE_LEN'].expression='20'


ParameterGeom['MAGNET_ANGLE'].delete()
ParameterGeom['MAGNET_ANGLE'].usedByWithName()
ParameterGeom['MAGNET_ANGLE'].delete()
saveProject()

saveProject()

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[244],
                            Point[241]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[241],
                            Point[244]],
                  nature=Nature['STANDARD'])

LineArcPivotCoord[277].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2',
                      'BETA_DEG/2-1'],
                 nature=Nature['STANDARD'])

lastInstance = ParameterGeom(name='ROTOR_TIP_GAP',
              expression='2')

Point[243].uvw=['ROTOR_DIA/2',
                'ROTOR_TIP_GAP',
                '0']


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2',
                      '-ROTOR_TIP_GAP/2'],
                 nature=Nature['STANDARD'])

lastInstance = ParameterGeom(name='ROTOR_TIP_DEPTH',
              expression='2')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2-ROTOR_TIP_DEPTH',
                      '-ROTOR_TIP_GAP/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2-ROTOR_TIP_DEPTH',
                      'ROTOR_TIP_GAP/2'],
                 nature=Nature['STANDARD'])

Point[261].uvw=['ROTOR_DIA/2-ROTOR_TIP_DEPTH',
                'ROTOR_TIP_GAP',
                '0']


Point[261].uvw=['ROTOR_DIA/2-ROTOR_TIP_DEPTH',
                'ROTOR_TIP_GAP/2',
                '0']


Point[243].uvw=['ROTOR_DIA/2',
                'ROTOR_TIP_GAP/2',
                '0']


saveProject()

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[243],
                            Point[247]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[248],
                            Point[245]],
                  nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[261],
                      Point[243]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[246],
                      Point[245]],
            nature=Nature['STANDARD'])

ParameterGeom['MAGNET_ANGLE'].delete()
ParameterGeom['MAGNET_ANGLE'].usedByWithName()
ParameterGeom['MAGNET_ANGLE'].usedByWithName()
ParameterGeom['MAGNET_ANGLE'].delete()
Scenario['ONDULATION_COUPLE'].delete()
ParameterGeom['MAGNET_ANGLE'].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[261],
                      Point[246]],
            nature=Nature['STANDARD'])

saveProject()

PointCoordinates[246,261,243,245].color=Color['Pink_Dark']


saveProject()

lastInstance = ParameterGeom(name='MAGNET_LENTH',
              expression='10')

ParameterGeom['MAGNET_LENTH'].name='MAGNET_LENGTH'


ParameterGeom['MAGNET_THICK'].name='MAGNET_THICK_A'


lastInstance = ParameterGeom(name='MAGNET_THICK_B',
              expression='4')

saveProject()

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2-ROTOR_TIP_DEPTH',
                      'MAGNET_THICK_A/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2-ROTOR_TIP_DEPTH',
                      '-MAGNET_THICK_A/2'],
                 nature=Nature['STANDARD'])

ParameterGeom['MAGNET_THICK_A'].expression='5'


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2-ROTOR_TIP_DEPTH-MAGNET_LENGTH',
                      '-MAGNET_THICK_A/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2-ROTOR_TIP_DEPTH-MAGNET_LENGTH',
                      'MAGNET_THICK_A/2'],
                 nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[265],
                      Point[264]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[265],
                      Point[262]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[264],
                      Point[263]],
            nature=Nature['STANDARD'])

saveProject()

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[261],
                      Point[262]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[263],
                      Point[246]],
            nature=Nature['STANDARD'])

ParameterGeom['MAGNET_LENGTH'].expression='15'


ParameterGeom['MAGNET_THICK_A'].expression='8'


ParameterGeom['MAGNET_THICK_A'].expression='12'


Point[265].uvw=['ROTOR_DIA/2-ROTOR_TIP_DEPTH-MAGNET_LENGTH',
                'MAGNET_THICK_B/2',
                '0']


Point[264].uvw=['ROTOR_DIA/2-ROTOR_TIP_DEPTH-MAGNET_LENGTH',
                '-MAGNET_THICK_B/2',
                '0']


saveProject()

PointCoordinates[262,263,264,265].color=Color['Pink_Dark']


saveProject()

ParameterGeom['MAGNET_THICK_A'].expression='15'


ParameterGeom['MAGNET_THICK_B'].expression='10'


saveProject()

