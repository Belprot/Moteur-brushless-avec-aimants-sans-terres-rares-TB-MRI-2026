#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v2\MSAP_v2.1_D.FLU\persistent\Jython_log\Project_PyFlux_Log_3.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

saveProjectAs('MSAP_v2.1_D.FLU')

Point[ALL].mesh=MeshPoint['AIR_GAP']


saveProject()

PointInfiniteBox[329,325,330,326,323,327,324,328].mesh=MeshPoint['INFINITE']


Point[268,244,261,241,292,288,284,280,276,272].mesh=MeshPoint['AIR']


Point[270,299,300,269,266,297,265,298,263,295,264,296,245,247,246,248,294,313,293,314,311,290,312,289,309,286,310,285,307,282,308,281,305,278,304,273,301,274,306,277].mesh=MeshPoint['MAGNET']


Point[275,271,267,262,242,243,291,287,283,279].mesh=MeshPoint['ROTOR_IRON']


MeshPoint['ROTOR_IRON'].value='0.5'


saveProject()

meshLines()

Point[128,106,105,98,97,22,1,10,256,234,233,219,218,204,203,189,188,174,159,173,158,144,143,129,130,131,132,142,141,147,146,145,157,156,161,162,160,171,172,177,176,175,186,187,192,191,190,202,201,207,206,205,217,216,222,221,220,232,231,237,236,235,255,254,258,257,21,4,20,18,2,23,96,95,101,100,99,119,118,108,109,107,127,126].mesh=MeshPoint['STATOR_IRON']


saveProject()

deleteMesh()

meshLines()

deleteMesh()

MeshPoint['MEDIUM'].delete()
MeshPoint['SMALL'].delete()
MeshPoint['LARGE'].delete()
MeshPoint['STATOR_IRON'].value='0.5'


saveProject()

meshLines()

MeshPoint['STATOR_IRON'].value='2'


MeshPoint['ROTOR_IRON'].value='2'


saveProject()

deleteMesh()

meshLines()

MeshPoint['AIR'].value='5'


deleteMesh()

meshLines()

MeshPoint['AIR'].value='2'


deleteMesh()

meshLines()

meshFaces()

MeshPoint['AIR_GAP'].value='0.4'


deleteMesh()

saveProject()

MeshPoint['MAGNET'].value='0.4'


FaceAutomatic[74,75,76,77,78,79,80,81,8,73].meshGenerator=MeshGenerator['MAPPED']


saveProject()

meshLines()

meshFaces()

saveProject()

saveProject()

saveProject()

checkMesh()

checkMesh()

lastInstance = ParameterGeom(name='KF',
              expression='0.97')

lastInstance = ParameterGeom(name='Z_EXTRUSION',
              expression='40')

lastInstance = ApplicationMagneticDC2D(domain2D=Domain2DPlane(lengthUnit=LengthUnit['MILLIMETER'],
                                               depth='Z_EXTRUSION*KF'),
                        coilCoefficient=CoilCoefficientAutomatic())

saveProject()

saveProject()

lastInstance = VariationParameterPilot(name='CURRENT',
                        referenceValue=0.0)

lastInstance = VariationParameterPilot(name='TURNS_NBR',
                        referenceValue=21.0)

lastInstance = Material(name='COPPER',
         propertyBH=PropertyBhLinear(mur='1'))

lastInstance = Material(name='ST52_ROTOR_IRON',
         propertyBH=PropertyBhNonlinearJmu(initialMur='1500',
                                           js='1.65'))

lastInstance = Material(name='N35H_MAGNET',
         propertyBH=PropertyBhNonlinearJmu(initialMur='1.21',
                                           js='1.05'))

saveProject()

Material(name='Cogent_M400_50A_50Hz : AC Curve 50 Hz - Magsoft 11-27-13', propertyBH=PropertyBhNonlinearSpline(splinePoints=[BHPoint(h=0.0, b=0.0), BHPoint(h=25.891343585587073, b=0.5355541690888718), BHPoint(h=49.35537371002536, b=0.7774252160050468), BHPoint(h=98.71074742005072, b=1.0358791404494088), BHPoint(h=149.27977786065048, b=1.1678769052256648), BHPoint(h=212.49106591140017, b=1.2618180286222436), BHPoint(h=291.5051759748373, b=1.3311007209564598), BHPoint(h=390.2728135541337, b=1.3837586861818183), BHPoint(h=513.7323605282542, b=1.4249397584132968), BHPoint(h=668.0567942459048, b=1.4581356490049706), BHPoint(h=860.9623363929682, b=1.485843645607374), BHPoint(h=1102.0942640767973, b=1.5099484488531214), BHPoint(h=1403.5091736815837, b=1.5319575145961055), BHPoint(h=1780.2778106875667, b=1.5531563820144836), BHPoint(h=2251.2386069450454, b=1.5747193914191557), BHPoint(h=2839.939602266894, b=1.5977959102814445), BHPoint(h=3575.8158464192043, b=1.6235843525805675), BHPoint(h=4495.661151609593, b=1.6534021819831566), BHPoint(h=5645.467783097578, b=1.6887579882092183), BHPoint(h=7082.726072457559, b=1.730275248616414), BHPoint(h=8879.298934157536, b=1.7754547756755386), BHPoint(h=11125.015011282507, b=1.8232183216000384), BHPoint(h=13932.16010768872, b=1.8722833213927026), BHPoint(h=17441.091478196486, b=1.9210705637947214), BHPoint(h=21827.255691331193, b=1.967796108286372), BHPoint(h=27309.96095774958, b=2.010583804700174), BHPoint(h=34163.34254077256, b=2.047571405308652), BHPoint(h=42730.06951955128, b=2.076983488059366), BHPoint(h=53438.4782430247, b=2.0971527722669214), BHPoint(h=58782.32606732717, b=2.103868049493614)], equivalentHarmonicCurve=EquivalentBhUnmodified()), propertyJE=PropertyJeLinear(rho='4.2E-7'), volumicMass='7650')

saveProject()

lastInstance = CoilConductorImposedCurrent(name='COIL_PH_A',
                            rmsModulus='0')

lastInstance = CoilConductorImposedCurrent(name='COIL_PH_B',
                            rmsModulus='0')

lastInstance = CoilConductorImposedCurrent(name='COIL_PH_C',
                            rmsModulus='0')

displayArrowsOnMagnet()

Face[92].region=RegionFace['STATIC_AIR']


Face[92].color=Color['Turquoise']


displayArrowsOnMagnet()

RegionFace['ROTOR_IRON'].magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['ST52_ROTOR_IRON'])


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

RegionFace['PH_A_M'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='TURNS_NBR',
                                                                                                      seriesParallel=AllInSeries(),
                                                                                                      electricComponent=CoilConductor['COIL_PH_A']))


RegionFace['PH_A_P'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='TURNS_NBR',
                                                                                                      seriesParallel=AllInSeries(),
                                                                                                      electricComponent=CoilConductor['COIL_PH_A']))


RegionFace['PH_B_M'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='TURNS_NBR',
                                                                                                      seriesParallel=AllInSeries(),
                                                                                                      electricComponent=CoilConductor['COIL_PH_B']))


RegionFace['PH_B_P'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='TURNS_NBR',
                                                                                                      seriesParallel=AllInSeries(),
                                                                                                      electricComponent=CoilConductor['COIL_PH_B']))


RegionFace['PH_C_M'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='TURNS_NBR',
                                                                                                      seriesParallel=AllInSeries(),
                                                                                                      electricComponent=CoilConductor['COIL_PH_C']))


RegionFace['PH_C_P'].magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='TURNS_NBR',
                                                                                                      seriesParallel=AllInSeries(),
                                                                                                      electricComponent=CoilConductor['COIL_PH_C']))


saveProject()

RegionFace['STATIC_AIR'].magneticDC2D=MagneticDC2DFaceVacuum()


RegionFace['MOBILE_AIR'].magneticDC2D=MagneticDC2DFaceVacuum()


RegionFace['INFINITE'].magneticDC2D=MagneticDC2DFaceVacuum()


saveProject()

viewGeometry['MAINVIEW'].setProperties(properties=['fullDevice=true'])

viewGeometry['MAINVIEW'].setProperties(properties=['fullDevice=false'])

saveProject()

deleteArrows()

displayArrowsOnMagnet()

Material['N35H_MAGNET'].propertyBH=PropertyBhMagnetOneDirection(br='1.21',
                                                                mur='1.05')


orientRegSurfMaterial(region=RegionFace['MAGNET_1'],coordSys=CoordSys['MAGNET_1'],orientation='Direction',angle='0')
orientRegSurfMaterial(region=RegionFace['MAGNET_10'],coordSys=CoordSys['MAGNET_10'],orientation='Direction',angle='180')
orientRegSurfMaterial(region=RegionFace['MAGNET_2'],coordSys=CoordSys['MAGNET_2'],orientation='Direction',angle='180')
orientRegSurfMaterial(region=RegionFace['MAGNET_3'],coordSys=CoordSys['MAGNET_3'],orientation='Direction',angle='0')
orientRegSurfMaterial(region=RegionFace['MAGNET_4'],coordSys=CoordSys['MAGNET_4'],orientation='Direction',angle='180')
orientRegSurfMaterial(region=RegionFace['MAGNET_5'],coordSys=CoordSys['MAGNET_5'],orientation='Direction',angle='0')
orientRegSurfMaterial(region=RegionFace['MAGNET_6'],coordSys=CoordSys['MAGNET_6'],orientation='Direction',angle='180')
orientRegSurfMaterial(region=RegionFace['MAGNET_7'],coordSys=CoordSys['MAGNET_7'],orientation='Direction',angle='0')
orientRegSurfMaterial(region=RegionFace['MAGNET_8'],coordSys=CoordSys['MAGNET_8'],orientation='Direction',angle='180')
orientRegSurfMaterial(region=RegionFace['MAGNET_9'],coordSys=CoordSys['MAGNET_9'],orientation='Direction',angle='0')
saveProject()

displayArrowsOnMagnet()

deleteArrows()

saveProject()

saveProject()

PathArcCenterAngle(name='Path_1',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=720),
                   regionFace='STATIC_AIR',
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['XY1'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='INT_STAT_D-0.5')


Path[2].setInvisible()

PathArcCenterAngle(name='PATH_2',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=720),
                   regionFace='STATIC_AIR',
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['XY1'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='INT_STAT_D/2 - 0.5')


cleanInvalidPaths()

Scenario(name='ReferenceValues')

Scenario['ReferenceValues'].adaptive = InactivatedAdaptive()

Scenario['ReferenceValues'].solve(projectName='MSAP_v2.1_D.FLU')

displayIsovalues()

PathArcCenterAngle(name='Path_1',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=720),
                   regionFace='STATIC_AIR',
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['XY1'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180'],
                   radius='INT_STAT_D/2 - 0.5')


lastInstance = CompoundPath(name='AIR_GAP_path',
             paths=[Path['PATH_1']],
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['REFERENCEVALUES'].solve(projectName='MSAP_v2.1_D.FLU')

displayIsovalues()

SpatialCurve(name='SpatialCurve_1',
             compoundPath=CompoundPath['AIR_GAP_PATH'],
             formula=['B*N'])

saveProject()

displayIsolines()

displayIsovalues()

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

Path[2].setInvisible()

PathArcCenterAngle(name='PATH_2',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=720),
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['XY1'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '180 '],
                   radius='INT_STAT_D/2-0.5')


CompoundPath['AIR_GAP_PATH'].paths=[Path['PATH_2']]


cleanInvalidPaths()

Scenario['REFERENCEVALUES'].solve(projectName='MSAP_v2.1_D.FLU')

displayIsovalues()

SpatialCurve(name='SpatialCurve_1',
             compoundPath=CompoundPath['AIR_GAP_PATH'],
             formula=['B*N'])

displayIsolines()

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

checkMesh()

deleteMesh()

ParameterGeom['TOOTH_TIP_LEN'].expression='4'


ParameterGeom['TOOTH_THICK'].expression='8'


ParameterGeom['TOOTH_TIP_THICK'].expression='12.5+2'


saveProject()

meshLines()

meshFaces()

Scenario['REFERENCEVALUES'].solve(projectName='MSAP_v2.1_D.FLU')

displayIsovalues()

displayIsovalues()

displayIsolines()

SpatialCurve(name='SpatialCurve_1',
             compoundPath=CompoundPath['AIR_GAP_PATH'],
             formula=['B*N'])

displayIsovalues()

displayIsovalues()

displayIsovalues()

displayIsolines()

DeleteAllResults(deletePostprocessingResults='yes')

saveProject()

MeshPoint['STATOR_IRON'].value='1'


meshLines()

meshFaces()

saveProject()

checkMesh()

Scenario['REFERENCEVALUES'].solve(projectName='MSAP_v2.1_D.FLU')

displayIsovalues()

displayIsolines()

displayIsovalues()

SpatialCurve(name='SpatialCurve_1',
             compoundPath=CompoundPath['AIR_GAP_PATH'],
             formula=['B*N'])

displayIsovalues()

displayIsolines()

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Material['N35H_MAGNET'].propertyBH=PropertyBhMagnetOneDirection(br='0.8',
                                                                mur='1.05')

Material['N35H_MAGNET'].name='N35H_MAGNET : Br 1.21'

endMacroTransaction()

saveProject()

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['REFERENCEVALUES'].solve(projectName='MSAP_v2.1_D.FLU')

displayIsovalues()

SpatialCurve(name='SpatialCurve_1',
             compoundPath=CompoundPath['AIR_GAP_PATH'],
             formula=['B*N'])

displayArrows()

displayIsovalues()

displayIsolines()

displayArrows()

PathArcCenterAngle(name='Path_1',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=300),
                   regionFace='MOBILE_AIR',
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['XY1'],
                   centerCoord=['0',
                                '0'],
                   angle=['-180',
                          '-45'],
                   radius='INT_STAT_D/2-0.5')


cleanInvalidPaths()

PathArcCenterAngle(name='Path_1',
                   pathDiscretization=IntervalPathDiscretization(intervalNumber=400),
                   regionFace='MOBILE_AIR',
                   color=Color['White'],
                   visibility=Visibility['VISIBLE'],
                   coordSys=CoordSys['XY1'],
                   centerCoord=['0',
                                '0'],
                   angle=['-190',
                          '-45'],
                   radius='INT_STAT_D/2-0.5')


lastInstance = CompoundPath(name='test',
             paths=[Path['PATH_1']],
             color=Color['Turquoise'],
             visibility=Visibility['VISIBLE'])

cleanInvalidPaths()

displayIsolines()

saveProject()

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['REFERENCEVALUES'].solve(projectName='MSAP_v2.1_D.FLU')

displayIsovalues()

displayIsovalues()

SpatialCurve(name='SpatialCurve_1',
             compoundPath=CompoundPath['TEST'],
             formula=['B*N'])

displayIsovalues()

displayIsolines()

displayIsovalues()

displayArrows()

displayIsolines()

displayIsovalues()

displayArrows()

displayIsovalues()

displayIsovalues()

displayIsovalues()

displayIsovalues()

displayIsovalues()

displayIsovalues()

Material['COGENT_M400_50A_50HZ'].displayMagneticProperty(minimumBoundH=0.0,
                        maximumBoundH=100000.0)

saveProject()

displayIsovalues()

displayIsolines()

displayIsolines()

displayIsovalues()

displayIsovalues()

displayIsovalues()

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

MeshPoint['ROTOR_IRON'].value='1'


saveProject()

MeshPoint['INFINITE'].value='10'


meshLines()

meshFaces()

saveProject()

checkMesh()

Scenario['REFERENCEVALUES'].solve(projectName='MSAP_v2.1_D.FLU')

saveProject()

SpatialCurve(name='SpatialCurve_1',
             compoundPath=CompoundPath['TEST'],
             formula=['B*N'])

saveProject()

