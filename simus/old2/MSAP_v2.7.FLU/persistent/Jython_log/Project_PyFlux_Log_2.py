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

#! Fri May 08 22:41:52 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.3.FLU')

result = checkGeometry()

MeshPoint['STATOR_IRON'].value='0.5'


deleteMesh()

meshFaces()

saveProject()

lastInstance = Material(name='COPPER',
         propertyBH=PropertyBhLinear(mur='1'))

Material['IRON_ST52'].name='ROTOR_IRON : IRON_ST52'


Material['N35H'].name='N35H_MAGNET'


Material['ROTOR_IRON'].name='ST52_ROTOR_IRON'


Material(name='Cogent_M400_50A_50Hz : AC Curve 50 Hz - Magsoft 11-27-13', propertyBH=PropertyBhNonlinearSpline(splinePoints=[BHPoint(h=0.0, b=0.0), BHPoint(h=25.891343585587073, b=0.5355541690888718), BHPoint(h=49.35537371002536, b=0.7774252160050468), BHPoint(h=98.71074742005072, b=1.0358791404494088), BHPoint(h=149.27977786065048, b=1.1678769052256648), BHPoint(h=212.49106591140017, b=1.2618180286222436), BHPoint(h=291.5051759748373, b=1.3311007209564598), BHPoint(h=390.2728135541337, b=1.3837586861818183), BHPoint(h=513.7323605282542, b=1.4249397584132968), BHPoint(h=668.0567942459048, b=1.4581356490049706), BHPoint(h=860.9623363929682, b=1.485843645607374), BHPoint(h=1102.0942640767973, b=1.5099484488531214), BHPoint(h=1403.5091736815837, b=1.5319575145961055), BHPoint(h=1780.2778106875667, b=1.5531563820144836), BHPoint(h=2251.2386069450454, b=1.5747193914191557), BHPoint(h=2839.939602266894, b=1.5977959102814445), BHPoint(h=3575.8158464192043, b=1.6235843525805675), BHPoint(h=4495.661151609593, b=1.6534021819831566), BHPoint(h=5645.467783097578, b=1.6887579882092183), BHPoint(h=7082.726072457559, b=1.730275248616414), BHPoint(h=8879.298934157536, b=1.7754547756755386), BHPoint(h=11125.015011282507, b=1.8232183216000384), BHPoint(h=13932.16010768872, b=1.8722833213927026), BHPoint(h=17441.091478196486, b=1.9210705637947214), BHPoint(h=21827.255691331193, b=1.967796108286372), BHPoint(h=27309.96095774958, b=2.010583804700174), BHPoint(h=34163.34254077256, b=2.047571405308652), BHPoint(h=42730.06951955128, b=2.076983488059366), BHPoint(h=53438.4782430247, b=2.0971527722669214), BHPoint(h=58782.32606732717, b=2.103868049493614)], equivalentHarmonicCurve=EquivalentBhUnmodified()), propertyJE=PropertyJeLinear(rho='4.2E-7'), volumicMass='7650')

deleteMesh()

MeshPoint['AIR_GAP'].value='0.5'


meshFaces()

saveProject()

ParameterGeom['KF'].name='KF_X : Coef de foisonnement'


Application[2].domain2D=Domain2DPlane(lengthUnit=LengthUnit['MILLIMETER'],
                                      depth='40*0.97')


ParameterGeom['KF_X'].delete()
lastInstance = VariationParameterPilot(name='KF : Coef de foisonnement',
                        referenceValue=0.97)

Application[2].domain2D=Domain2DPlane(lengthUnit=LengthUnit['MILLIMETER'],
                                      depth='40*KF')


lastInstance = VariationParameterPilot(name='CURRENT_PH_A',
                        referenceValue=0.0)

lastInstance = VariationParameterPilot(name='CURRENT_PH_B',
                        referenceValue=0.0)

lastInstance = VariationParameterPilot(name='CURRENT_PH_C',
                        referenceValue=0.0)

lastInstance = VariationParameterPilot(name='TURNS_NBR',
                        referenceValue=21.0)

RegionFace['MOBILE_AIR'].magneticDC2D=MagneticDC2DFaceVacuum()


RegionFace['ROTOR_IRON'].magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['ST52_ROTOR_IRON'])


RegionFace['STATIC_AIR'].magneticDC2D=MagneticDC2DFaceVacuum()


RegionFace['STATOR_IRON'].magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['COGENT_M400_50A_50HZ'])


startMacroTransaction()
RegionFace['MAGNET_1'].magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['N35H_MAGNET'])

RegionFace['MAGNET_10'].magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['N35H_MAGNET'])

RegionFace['MAGNET_2'].magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['N35H_MAGNET'])

RegionFace['MAGNET_3'].magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['N35H_MAGNET'])

RegionFace['MAGNET_4'].magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['N35H_MAGNET'])

RegionFace['MAGNET_5'].magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['N35H_MAGNET'])

RegionFace['MAGNET_6'].magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['N35H_MAGNET'])

RegionFace['MAGNET_7'].magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['N35H_MAGNET'])

RegionFace['MAGNET_8'].magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['N35H_MAGNET'])

RegionFace['MAGNET_9'].magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['N35H_MAGNET'])

endMacroTransaction()

saveProject()

VariationParameterPilot['CURRENT_PH_B','CURRENT_PH_C'].delete()
VariationParameter['CURRENT_PH_A'].name='CURRENT'


RegionFace['PH_A_M'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='4*TURNS_NBR',
                                                                                                      seriesParallel=AllInSeries()))


RegionFace['PH_A_P'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='4*TURNS_NBR',
                                                                                                      seriesParallel=AllInSeries()))


RegionFace['PH_B_M'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='4*TURNS_NBR',
                                                                                                      seriesParallel=AllInSeries()))


RegionFace['PH_B_P'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='4*TURNS_NBR',
                                                                                                      seriesParallel=AllInSeries()))


RegionFace['PH_C_M'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='4*TURNS_NBR',
                                                                                                      seriesParallel=AllInSeries()))


RegionFace['PH_C_P'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='4*TURNS_NBR',
                                                                                                      seriesParallel=AllInSeries()))


lastInstance = CoilConductorImposedCurrent(name='COIL_PH_A',
                            rmsModulus='CURRENT')

lastInstance = CoilConductorImposedCurrent(name='COIL_PH_B',
                            rmsModulus='CURRENT')

lastInstance = CoilConductorImposedCurrent(name='COIL_PH_C',
                            rmsModulus='CURRENT')

RegionFace['PH_A_M'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='4*TURNS_NBR',
                                                                                                      seriesParallel=AllInSeries(),
                                                                                                      electricComponent=CoilConductor['COIL_PH_A']))


RegionFace['PH_A_P'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='4*TURNS_NBR',
                                                                                                      seriesParallel=AllInSeries(),
                                                                                                      electricComponent=CoilConductor['COIL_PH_A']))


RegionFace['PH_B_M'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='4*TURNS_NBR',
                                                                                                      seriesParallel=AllInSeries(),
                                                                                                      electricComponent=CoilConductor['COIL_PH_B']))


RegionFace['PH_B_P'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='4*TURNS_NBR',
                                                                                                      seriesParallel=AllInSeries(),
                                                                                                      electricComponent=CoilConductor['COIL_PH_B']))


RegionFace['PH_C_M'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='4*TURNS_NBR',
                                                                                                      seriesParallel=AllInSeries(),
                                                                                                      electricComponent=CoilConductor['COIL_PH_C']))


RegionFace['PH_C_P'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='4*TURNS_NBR',
                                                                                                      seriesParallel=AllInSeries(),
                                                                                                      electricComponent=CoilConductor['COIL_PH_C']))


saveProject()

orientRegSurfMaterial(region=RegionFace['MAGNET_1'],coordSys=CoordSys['MAGNET_1'],orientation='Direction',angle='0')
orientRegSurfMaterial(region=RegionFace['MAGNET_10'],coordSys=CoordSys['MAGNET_2'],orientation='Direction',angle='0')
orientRegSurfMaterial(region=RegionFace['MAGNET_2'],coordSys=CoordSys['MAGNET_3'],orientation='Direction',angle='0')
orientRegSurfMaterial(region=RegionFace['MAGNET_3'],coordSys=CoordSys['MAGNET_4'],orientation='Direction',angle='0')
orientRegSurfMaterial(region=RegionFace['MAGNET_4'],coordSys=CoordSys['MAGNET_5'],orientation='Direction',angle='0')
orientRegSurfMaterial(region=RegionFace['MAGNET_5'],coordSys=CoordSys['MAGNET_6'],orientation='Direction',angle='0')
orientRegSurfMaterial(region=RegionFace['MAGNET_6'],coordSys=CoordSys['MAGNET_7'],orientation='Direction',angle='0')
orientRegSurfMaterial(region=RegionFace['MAGNET_7'],coordSys=CoordSys['MAGNET_8'],orientation='Direction',angle='0')
orientRegSurfMaterial(region=RegionFace['MAGNET_8'],coordSys=CoordSys['MAGNET_9'],orientation='Direction',angle='0')
orientRegSurfMaterial(region=RegionFace['MAGNET_9'],coordSys=CoordSys['MAGNET_10'],orientation='Direction',angle='0')
displayArrowsOnMagnet()

Face[59].region=RegionFace['INFINITE']


deleteMesh()

meshFaces()

displayArrowsOnMagnet()

orientRegSurfMaterial(region=RegionFace['MAGNET_2'],coordSys=CoordSys['MAGNET_3'],orientation='Direction',angle='90')
orientRegSurfMaterial(region=RegionFace['MAGNET_2'],coordSys=CoordSys['MAGNET_3'],orientation='Direction',angle='0')
CoordSys['MAGNET_10'].parentCoordSys=GlobalUnits(lengthUnit=LengthUnit['MILLIMETER'],
                                                 angleUnit=AngleUnit['DEGREE'])


CoordSys['MAGNET_10'].parentCoordSys=Local(coordSys=CoordSys['ROTOR'])


CoordSys['MAGNET_10'].rotationAngles=RotationAngles(angleZ='10')


CoordSys['MAGNET_10'].rotationAngles=RotationAngles(angleZ='50')


CoordSys['MAGNET_10'].rotationAngles=RotationAngles(angleZ='0')


orientRegSurfMaterial(region=RegionFace['MAGNET_1'],coordSys=CoordSys['MAGNET_1'],orientation='Positive_Orthoradial',center=['0','0'],angle='0')
orientRegSurfMaterial(region=RegionFace['MAGNET_10'],coordSys=CoordSys['MAGNET_2'],orientation='Positive_Radial',center=['0','0'],angle='0')
orientRegSurfMaterial(region=RegionFace['MAGNET_2'],coordSys=CoordSys['MAGNET_3'],orientation='Positive_Radial',center=['0','0'],angle='0')
orientRegSurfMaterial(region=RegionFace['MAGNET_1'],coordSys=CoordSys['MAGNET_1'],orientation='Direction',center=['0','0'],angle='0')
orientRegSurfMaterial(region=RegionFace['MAGNET_10'],coordSys=CoordSys['MAGNET_2'],orientation='Direction',center=['0','0'],angle='-180')
orientRegSurfMaterial(region=RegionFace['MAGNET_2'],coordSys=CoordSys['MAGNET_3'],orientation='Direction',center=['0','0'],angle='0')
result = checkPhysic()

displayArrowsOnMagnet()

displayArrowsOnMagnet()

displayArrowsOnMagnet()

orientRegSurfMaterial(region=RegionFace['MAGNET_10'],coordSys=CoordSys['MAGNET_10'],orientation='Direction',angle='-180')
orientRegSurfMaterial(region=RegionFace['MAGNET_2'],coordSys=CoordSys['MAGNET_2'],orientation='Direction',angle='0')
orientRegSurfMaterial(region=RegionFace['MAGNET_3'],coordSys=CoordSys['MAGNET_3'],orientation='Direction',angle='0')
orientRegSurfMaterial(region=RegionFace['MAGNET_4'],coordSys=CoordSys['MAGNET_4'],orientation='Direction',angle='0')
orientRegSurfMaterial(region=RegionFace['MAGNET_5'],coordSys=CoordSys['MAGNET_5'],orientation='Direction',angle='0')
orientRegSurfMaterial(region=RegionFace['MAGNET_6'],coordSys=CoordSys['MAGNET_6'],orientation='Direction',angle='0')
orientRegSurfMaterial(region=RegionFace['MAGNET_7'],coordSys=CoordSys['MAGNET_7'],orientation='Direction',angle='0')
orientRegSurfMaterial(region=RegionFace['MAGNET_8'],coordSys=CoordSys['MAGNET_8'],orientation='Direction',angle='0')
orientRegSurfMaterial(region=RegionFace['MAGNET_9'],coordSys=CoordSys['MAGNET_9'],orientation='Direction',angle='0')
orientRegSurfMaterial(region=RegionFace['MAGNET_10'],coordSys=CoordSys['MAGNET_10'],orientation='Direction',angle='0')
displayArrowsOnMagnet()

orientRegSurfMaterial(region=RegionFace['MAGNET_10'],coordSys=CoordSys['MAGNET_10'],orientation='Direction',angle='-180')
orientRegSurfMaterial(region=RegionFace['MAGNET_2'],coordSys=CoordSys['MAGNET_2'],orientation='Direction',angle='-180')
orientRegSurfMaterial(region=RegionFace['MAGNET_4'],coordSys=CoordSys['MAGNET_4'],orientation='Direction',angle='-180')
orientRegSurfMaterial(region=RegionFace['MAGNET_6'],coordSys=CoordSys['MAGNET_6'],orientation='Direction',angle='-180')
orientRegSurfMaterial(region=RegionFace['MAGNET_8'],coordSys=CoordSys['MAGNET_8'],orientation='Direction',angle='-180')
displayArrowsOnMagnet()

displayArrowsOnMagnet()

lastInstance = RegionFace(name='AIR',
           magneticDC2D=MagneticDC2DFaceVacuum(),
           visibility=Visibility['VISIBLE'])

RegionFace['AIR'].color=Color['Blue_Light']


deleteMesh()

FaceAutomatic[69].assignRegion(region=RegionFace['AIR'])

FaceAutomatic[70].assignRegion(region=RegionFace['AIR'])

FaceAutomatic[59].assignRegion(region=RegionFace['AIR'])

saveProject()

meshFaces()

displayArrowsOnMagnet()

RegionFace['INFINITE'].delete()
saveProject()

displayArrowsOnMagnet()

deleteArrows()

displayArrowsOnMagnet()

deleteArrows()

saveProject()

