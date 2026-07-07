#! Flux2D 25.0
#! Tue Jul 07 13:23:42 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref/MSAP_v1.0_A_THICKER_MOT_DEFLUX_SOLVED_C.FLU')

displayIsovalues()

PathArcCenterAngle(name='mid_path_mag',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=1000),
                   color=Color['Red'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['ROTOR'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='ROTOR_DIA/2+MAGNET_THICK/2')


lastInstance = CompoundPath(name='mid_path_mag',
             paths=[Path['MID_PATH_MAG']],
             mechanicalSet=MechanicalSet['ROTOR'],
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

cleanInvalidPaths()

Curve2d['SENSOR_MAGNET_OK_11'].visible=0

Curve2d['SENSOR_MAGNET_OK_16'].visible=0

Animation['ANIMATION_2'].visible=0

Curve2d['SENSOR_MAGNET_OK_17'].visible=0

saveProject()

