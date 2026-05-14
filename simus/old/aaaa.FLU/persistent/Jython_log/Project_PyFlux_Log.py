#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v1\aaaa.FLU\persistent\Jython_log\Project_PyFlux_Log_2.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

saveProjectAs('aaaa.FLU')

lastInstance = ParameterGeom(name='dent_ep',
              expression='5')

lastInstance = ParameterGeom(name='Stator_dia',
              expression='125')

lastInstance = ParameterGeom(name='Stator_ep_culasse',
              expression='5')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR_CBN'],
                 uvw=['STATOR_DIA/2',
                      '0'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR_CBN'],
                 uvw=['STATOR_DIA/2-STATOR_EP_CULASSE',
                      'Asind(0.5*DENT_EP/(STATOR_DIA/2-STATOR_EP_CULASSE))'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR_CBN'],
                 uvw=['STATOR_DIA/2-STATOR_EP_CULASSE',
                      '-Asind(0.5*DENT_EP/(STATOR_DIA/2-STATOR_EP_CULASSE))'],
                 nature=Nature['STANDARD'])

ParameterGeom(name='dent_long',
              expression='10')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR_CBN'],
                 uvw=['STATOR_DIA/2-STATOR_EP_CULASSE-DENT_LONG',
                      'Asind(0.5*DENT_EP/(STATOR_DIA/2-STATOR_EP_CULASSE-dent_long))'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR_CBN'],
                 uvw=['STATOR_DIA/2-STATOR_EP_CULASSE-DENT_LONG',
                      '-Asind(0.5*DENT_EP/(STATOR_DIA/2-STATOR_EP_CULASSE-DENT_LONG))'],
                 nature=Nature['STANDARD'])

ParameterGeom['DENT_EP'].expression='6'


ParameterGeom['DENT_EP'].expression='4'


ParameterGeom['STATOR_EP_CULASSE'].expression='10'


saveProject()

