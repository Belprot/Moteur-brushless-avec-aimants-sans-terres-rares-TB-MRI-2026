#! Flux2D 25.0
newProject()

GeomMeshOptions[1].meshRelativeEpsilon=1.00000e-05

AidedMesh[1].aidedMeshState=AidedMeshInactivated()

SketcherOption[1].magnetizationGrid=MagnetizationGrid(gridActivation='OUI',lengthGridCell=10.0,cellSubdivision=10,subdivisionPoint=10)

saveProjectAs('MSAP_v2.0.FLU')

lastInstance = ParameterGeom(name='EXT_DIA_STAT',
              expression='125')

lastInstance = ParameterGeom(name='CYL_HEAD_THICKNESS_STAT',
              expression='5')

lastInstance = ParameterGeom(name='tooth_thickness',
              expression='2')

lastInstance = ParameterGeom(name='tooth_length',
              expression='10')

lastInstance = ParameterGeom(name='air_gap_thickness',
              expression='1')

lastInstance = CoordSysCylindrical(name='STATOR',
                    parentCoordSys=Local(coordSys=CoordSys['XY1']),
                    origin=['0',
                            '0'],
                    rotationAngles=RotationAngles(angleZ='0'),
                    visibility=Visibility['VISIBLE'])

lastInstance = CoordSysCylindrical(name='ROTOR',
                    parentCoordSys=Local(coordSys=CoordSys['XY1']),
                    origin=['0',
                            '0'],
                    rotationAngles=RotationAngles(angleZ='0'),
                    visibility=Visibility['VISIBLE'])

viewGeometry['MAINVIEW'].setProperties(properties=['fullDevice=true'])

viewGeometry['MAINVIEW'].setProperties(properties=['fullDevice=false'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['XY1'],
                 uvw=['EXT_DIA_STAT',
                      '0'],
                 nature=Nature['STANDARD'])

Point[1].coordSys=CoordSys['STATOR']


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['EXT_DIA_STAT-CYL_HEAD_THICKNESS_STAT',
                      '0'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['EXT_DIA_STAT/2-CYL_HEAD_THICKNESS_STAT',
                      '0'],
                 nature=Nature['STANDARD'])

PointCoordinates[3].delete()
Point[2].uvw=['EXT_DIA_STAT/2-CYL_HEAD_THICKNESS_STAT',
              '0',
              '0']


Point[1].uvw=['EXT_DIA_STAT/2',
              '0',
              '0']


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['EXT_DIA_STAT/2-CYL_HEAD_THICKNESS_STAT',
                      '5'],
                 nature=Nature['STANDARD'])

Point[2].uvw=['EXT_DIA_STAT/2-CYL_HEAD_THICKNESS_STAT',
              'Asind(0.5*TOOTH_THICKNESS/(EXT_DIA_STAT/2-CYL_HEAD_THICKNESS_STAT))',
              '0']


PointCoordinates[3].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['XY1'],
                 uvw=['EXT_DIA_STAT/2-CYL_HEAD_THICKNESS_STAT',
                      '0'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['XY1'],
                 uvw=['EXT_DIA_STAT/2-CYL_HEAD_THICKNESS_STAT',
                      '-Asind(0.5*TOOTH_THICKNESS/(EXT_DIA_STAT/2-CYL_HEAD_THICKNESS_STAT))'],
                 nature=Nature['STANDARD'])

PointCoordinates[3].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['EXT_DIA_STAT/2-CYL_HEAD_THICKNESS_STAT-TOOTH_LENGTH',
                      'Asind(0.5*TOOTH_THICKNESS/(EXT_DIA_STAT/2-CYL_HEAD_THICKNESS_STAT-TOOTH_LENGTH))'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['EXT_DIA_STAT/2-CYL_HEAD_THICKNESS_STAT-TOOTH_LENGTH',
                      '-5'],
                 nature=Nature['STANDARD'])

ParameterGeom['CYL_HEAD_THICKNESS_STAT'].name='CYL_HEAD_THICK_STAT'


ParameterGeom['AIR_GAP_THICKNESS'].name='AIR_GAP_THICK'


ParameterGeom['TOOTH_THICKNESS'].name='TOOTH_THICK'


Point[5].uvw=['EXT_DIA_STAT/2-CYL_HEAD_THICK_STAT-TOOTH_LENGTH',
              '-Asind(0.5*TOOTH_THICK/(EXT_DIA_STAT/2-CYL_HEAD_THICK_STAT-TOOTH_LENGTH))',
              '0']


saveProject()

lastInstance = ParameterGeom(name='ALPHA',
              expression='Pi()/6')

lastInstance = ParameterGeom(name='ALPHA_DEG',
              expression='ALPHA*(180/Pi())')

ParameterGeom['CYL_HEAD_THICK_STAT'].name='yoke_thick'


ParameterGeom['EXT_DIA_STAT'].name='STATOR_DIA'


lastInstance = ParameterGeom(name='TOOTH_TIP_LENGH',
              expression='7')

ParameterGeom['TOOTH_TIP_LENGH'].name='TOOTH_TIP_LENGHT'


ParameterGeom['TOOTH_TIP_LENGHT'].name='TOOTH_TIP_LENGTH'


lastInstance = ParameterGeom(name='TOOTH_TIP_THICK',
              expression='4')

saveProject()

saveProject()

saveProject()

closeProject()

exit()
