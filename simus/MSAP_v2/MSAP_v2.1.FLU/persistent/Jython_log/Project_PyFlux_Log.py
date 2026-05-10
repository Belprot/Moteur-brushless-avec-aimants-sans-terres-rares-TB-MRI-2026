#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v2\MSAP_v2.1.FLU\persistent\Jython_log\Project_PyFlux_Log_1.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Fri May 08 09:21:54 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.1.FLU')

lastInstance = MeshPoint(name='MAGNET',
          lengthUnit=LengthUnit['MILLIMETER'],
          value='1',
          color=Color['Grey'])

lastInstance = MeshPoint(name='AIR_GAP',
          lengthUnit=LengthUnit['MILLIMETER'],
          value='0.2',
          color=Color['Grey'])

lastInstance = MeshPoint(name='STATOR_IRON',
          lengthUnit=LengthUnit['MILLIMETER'],
          value='4',
          color=Color['Grey'])

lastInstance = MeshPoint(name='ROTOR_IRON',
          lengthUnit=LengthUnit['MILLIMETER'],
          value='4',
          color=Color['Grey'])

lastInstance = MeshPoint(name='AIR',
          lengthUnit=LengthUnit['MILLIMETER'],
          value='10',
          color=Color['Grey'])

lastInstance = MeshPoint(name='INFINITE',
          lengthUnit=LengthUnit['MILLIMETER'],
          value='15',
          color=Color['Grey'])

lastInstance = InfiniteBoxDisc(DISCOID=['STAT_DIA',
                         'STAT_DIA*1.2'])

saveProject()

buildFaces()

Face[69].region=RegionFace['INFINITE']


PointCoordinates[244,241].mesh=MeshPoint['ROTOR_IRON']


Point[241,244,250,257,261,265,269,273,277,281].mesh=MeshPoint['ROTOR_IRON']


PointInfiniteBox[318,314,317,313,312,316,315,319].mesh=MeshPoint['INFINITE']


Point[62,44,43,32,31,22,1,10,214,196,195,177,176,158,157,139,138,120,119,101,100,82,81,63].mesh=MeshPoint['STATOR_IRON']


saveProject()

