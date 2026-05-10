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

saveProjectAs('MSAP_v2.2.FLU')

meshFaces()

deleteMesh()

MeshPoint['ROTOR_IRON'].value='1'


MeshPoint['STATOR_IRON'].value='1'


MeshPoint['MAGNET'].value='0.5'


MeshPoint['INFINITE'].value='10'


MeshPoint['AIR'].value='5'


saveProject()

meshFaces()

deleteMesh()

saveProject()

#! Fri May 08 16:52:43 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.2.FLU')

Point[ALL].mesh=MeshPoint['STATOR_IRON']


meshFaces()

deleteMesh()

PointInfiniteBox[313,317,312,316,315,319,318,314].mesh=MeshPoint['INFINITE']


Point[257,250,244,241,281,277,273,269,265,261].mesh=MeshPoint['ROTOR_IRON']


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['0',
                      '0'],
                 nature=Nature['STANDARD'])

Point[320].mesh=MeshPoint['AIR']


buildFaces()

meshFaces()

FaceAutomatic[50,51,52,53,54,55,56,57,39,49].assignMeshGenerator(meshGenerator=MeshGenerator['MAPPED'])

deleteMesh()

meshFaces()

deleteMesh()

Point[234,233,232,231,24,25,240,239,238,237,236,235,260,256,305,306,307,264,304,251,268,308,309,272,276,310,311,280,303,243,302,242].mesh=MeshPoint['AIR_GAP']


Point[291,262,259,288,289,258,255,286,287,254,252,284,253,285,247,245,246,248,283,300,301,282,298,279,278,299,296,275,297,274,294,271,290,263,293,266,292,295,270,267].mesh=MeshPoint['MAGNET']


meshLines()

meshFaces()

checkMesh()

deleteMesh()

Point[3,42,41,54,53,73,72,92,17,222,223,205,206,186,187,167,168,148,149,129,130,110,111,91].mesh=MeshPoint['AIR_GAP']


meshFaces()

Point[256,260,264,268,251,242,243,280,276,272].mesh=MeshPoint['ROTOR_IRON']


deleteMesh()

meshFaces()

MeshPoint['ROTOR_IRON'].value='0.5'


MeshPoint['AIR'].value='10'


deleteMesh()

meshFaces()

deleteMesh()

Point[257,250,244,241,281,277,273,269,265,261].mesh=MeshPoint['AIR']


MeshPoint['AIR'].value='5'


MeshPoint['AIR'].value='3'


meshFaces()

lastInstance = MeshPoint(name='STATOR_IRON_MEDIUM',
          lengthUnit=LengthUnit['MILLIMETER'],
          value='3',
          color=Color['Grey'])

Point[62,44,43,32,33,60,61,46,47,45,80,79,66,65,63,81,82,100,83,84,85,98,99,64,34,35,31,29,30,23,22,18,2,1,20,4,21,10,215,216,214,230,229,197,199,198,213,212,195,196,177,176,158,157,139,138,120,119,122,123,121,156,155,141,142,140,175,174,160,161,159,194,193,180,179,178,103,101,102,137,136,117,118].mesh=MeshPoint['STATOR_IRON_MEDIUM']


deleteMesh()

meshFaces()

MeshPoint['STATOR_IRON_MEDIUM'].value='2'


deleteMesh()

meshFaces()

MeshPoint['INFINITE'].value='15'


deleteMesh()

meshFaces()

MeshPoint['INFINITE'].value='10'


deleteMesh()

meshFaces()

saveProject()

saveProjectAs('MSAP_v2.3.FLU')

MeshPoint['ROTOR_IRON'].value='0.3'


deleteMesh()

meshFaces()

MeshPoint['ROTOR_IRON'].value='0.5'


MeshPoint['AIR'].value='2'


deleteMesh()

meshFaces()

lastInstance = ParameterGeom(name='KF : Coef de foisonnement',
              expression='0.97')

lastInstance = ApplicationMagneticDC2D(domain2D=Domain2DPlane(lengthUnit=LengthUnit['MILLIMETER'],
                                               depth='40*KF'),
                        coilCoefficient=CoilCoefficientAutomatic())

saveProject()

lastInstance = Material(name='IRON_ST52',
         propertyBH=PropertyBhNonlinearJmu(initialMur='1500',
                                           js='1.65'))

lastInstance = Material(name='N35H',
         propertyBH=PropertyBhMagnetOneDirection(br='1.21',
                                                 mur='911'))

saveProject()

saveProject()

