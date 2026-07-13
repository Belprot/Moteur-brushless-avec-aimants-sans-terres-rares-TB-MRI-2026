#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3_export2.FLU')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['0',
                      '0'],
                 nature=Nature['STANDARD'])

ParameterGeom['BETA'].name='BETA : 1'


ParameterGeom['ALPHA'].name='ALPHA : 1'


saveProject()

CreateFluxMotorInnerMagnetWithGeometricParameter(res_file_name='../../../../Downloads/cocococococ',
                                                 is_symmetric=1,
                                                 faces_yoke=[Face[2]],
                                                 faces_mag=[Face[3]],
                                                 lines_mag=[Line[323]],
                                                 cs_mag=[CoordSys['ROTOR']],
                                                 is_conseq=0)

saveProject()

closeProject()

exit()
