#! Flux2D 25.0
newProject()
import time
## FluxMotor version
ParameterGeom(name='FLUXMOTOR_VERSION : 2025.0.0', expression='0')
## Init pre_processing timer
pre_processing_timer_start=time.time()
## Geometry
DomainType[1].lengthUnit=LengthUnit['MILLIMETER']
DomainType[1].angleUnit=AngleUnit['DEGREE']
CoordSys['XY1'].parentCoordSys=GlobalUnits(lengthUnit=LengthUnit['MILLIMETER'], angleUnit=AngleUnit['DEGREE'])
## Periodicity
PeriodicityNumberZaxis(physicalType=PeriodicityAnticyclicType(), repetitionNumber='10', domainOriginAngle='0.0')
## Motor structural parameters
ParameterGeom(name='_OS_SN : Number of stator slots', expression='12.0')
ParameterGeom(name='_IM_PN : Number of rotor poles', expression='10.0')
ParameterGeom(name='_IM_ID : Rotor inner diameter', expression='21.0')
ParameterGeom(name='_IM_OD : Rotor outer diameter', expression='71.0')
ParameterGeom(name='_IM_SL : Rotor length', expression='38.8')
ParameterGeom(name='_OS_ID : Stator inner diameter', expression='73.0')
ParameterGeom(name='_OS_OD : Stator outer diameter', expression='125.0')
ParameterGeom(name='_OS_SL : Stator length', expression='38.8')
ParameterGeom(name='_L_EX : Additional lamination extension', expression='0.0')
ParameterGeom(name='_VS : Slot angular shift (Recommended value inferior to a slot pitch)', expression='0.0')
## Relative epsilon
startMacroTransaction()
GeomMeshOptions[1].geomRelativeEpsilon=2.972518302360169E-6
GeomMeshOptions[1].meshRelativeEpsilon=2.972518302360169E-6
endMacroTransaction()
## Motor geometry
## Inner magnet geometry
CoordSysCartesian(name='_IM_CART : Inner magnet - Reference cartesian coordinate system', parentCoordSys=GlobalUnits(lengthUnit=LengthUnit['MILLIMETER'], angleUnit=AngleUnit['DEGREE']), 
                  origin=['0.0', '0.0'], rotationAngles=RotationAngles(angleZ='0.0'),
                  visibility=Visibility['VISIBLE'])
CoordSysCylindrical(name='_IM_POLAR : Inner magnet - Reference polar coordinate system', parentCoordSys=GlobalUnits(lengthUnit=LengthUnit['MILLIMETER'], angleUnit=AngleUnit['DEGREE']),
                    origin=['0.0', '0.0'], rotationAngles=RotationAngles(angleZ='0.0'),
                    visibility=Visibility['VISIBLE'])
CoordSysCartesian(name='_IM_sym_cart : Inner magnet - Symmetric cartesian coordinate system', parentCoordSys=Local(coordSys=CoordSys['_IM_CART']), 
                  origin=['0.0', '0.0'], rotationAngles=RotationAngles(angleZ='18.0'),
                  visibility=Visibility['VISIBLE'])
CoordSysCylindrical(name='_IM_sym_polar : Inner magnet - Symmetric polar coordinate system', parentCoordSys=Local(coordSys=CoordSys['_IM_POLAR']),
                    origin=['0.0', '0.0'], rotationAngles=RotationAngles(angleZ='18.0'),
                    visibility=Visibility['VISIBLE'])
CoordSysCartesian(name='_IM_COORDSYS_3 : Inner magnet - Polarization coordinate system', parentCoordSys=Local(coordSys=CoordSys['_IM_sym_cart']), 
                  origin=['0.0', '0.0'], rotationAngles=RotationAngles(angleZ='0.0'),
                  visibility=Visibility['VISIBLE'])
## Points
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['32.75', '3.5'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['32.75', '0.0'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['13.75', '3.5'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['13.75', '0.75'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['13.75', '0.0'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['12.2271051612', '0.748598275174'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['11.9549080566', '2.67257803581'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['12.7793779191', '3.5'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['33.0', '3.5'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['34.9687979731', '1.47755484393'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['35.4683522299', '1.49866277028'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_polar'],
                 uvw=['35.5', '18.0'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['32.2861102518', '6.82693817255'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['31.3848650377', '10.1975608144'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['27.5806389726', '8.96149283687'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['33.0', '0.0'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_polar'],
                 uvw=['35.5', '0.0'], nature=Nature['STANDARD'])
## Lines
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[1], Point[2]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[1], Point[3]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[3], Point[4]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[4], Point[5]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[6], Point[4]], nature=Nature['STANDARD'])
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_IM_sym_polar'], pivotCoord=['0.0', '0.0'],
                  defPoint=[Point[6], Point[7]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[7], Point[8]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[8], Point[3]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[9], Point[1]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[9], Point[10]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[10], Point[11]], nature=Nature['STANDARD'])
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_IM_sym_polar'], pivotCoord=['0.0', '0.0'],
                  defPoint=[Point[11], Point[12]], nature=Nature['STANDARD'])
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_IM_sym_polar'], pivotCoord=['0.0', '0.0'],
                  defPoint=[Point[13], Point[14]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[15], Point[13]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[16], Point[9]], nature=Nature['STANDARD'])
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_IM_sym_polar'], pivotCoord=['0.0', '0.0'],
                  defPoint=[Point[17], Point[11]], nature=Nature['STANDARD'])
## Outer slot geometry
CoordSysCartesian(name='_OS_CART : Outer slot - Reference cartesian coordinate system', parentCoordSys=GlobalUnits(lengthUnit=LengthUnit['MILLIMETER'], angleUnit=AngleUnit['DEGREE']), 
                  origin=['0.0', '0.0'], rotationAngles=RotationAngles(angleZ='0.0'),
                  visibility=Visibility['VISIBLE'])
CoordSysCylindrical(name='_OS_POLAR : Outer slot - Reference polar coordinate system', parentCoordSys=GlobalUnits(lengthUnit=LengthUnit['MILLIMETER'], angleUnit=AngleUnit['DEGREE']),
                    origin=['0.0', '0.0'], rotationAngles=RotationAngles(angleZ='0.0'),
                    visibility=Visibility['VISIBLE'])
## Points
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_POLAR'],
                 uvw=['62.5', '0.0'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_POLAR'],
                 uvw=['62.5', '36.0'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_POLAR'],
                 uvw=['36.5', '0.0'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_POLAR'],
                 uvw=['36.5', '36.0'], nature=Nature['STANDARD'])
## Lines
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_OS_POLAR'], pivotCoord=['0.0', '0.0'],
                  defPoint=[Point[18], Point[19]], nature=Nature['STANDARD'])
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_OS_POLAR'], pivotCoord=['0.0', '0.0'],
                  defPoint=[Point[20], Point[21]], nature=Nature['STANDARD'])
## Shaft geometry
## Points
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_CART'],
                 uvw=['10.5', '0.0'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_CART'],
                 uvw=['8.494678440936948', '6.1717451490709685'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['XY1'],
                 uvw=['0.0', '0.0'], nature=Nature['STANDARD'])
## Lines
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_IM_CART'], pivotCoord=['0.0', '0.0'],
                  defPoint=[Point[22], Point[23]], nature=Nature['STANDARD'])
## Airgap geometry
## Points
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_CART'],
                 uvw=['36.0', '0.0'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_CART'],
                 uvw=['29.124611797498112', '21.160269082529034'], nature=Nature['STANDARD'])
## Lines
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_OS_CART'], pivotCoord=['0.0', '0.0'],
                  defPoint=[Point[25], Point[26]], nature=Nature['STANDARD'])
## Inner magnet transformations
TransfSymmetryLine2PT(name='_IM_magnetSym : Inner magnet - Symetry', coordSys=CoordSys['_IM_sym_polar'],
                      firstPoint=['0.0', '0.0' , '0'], secondPoint=['100.0', '0.0' , '0'])
sym=Line[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16].propagate(transformation=Transf['_IM_magnetSym'], repetitionNumber=1)
symLines=sym.get('lines')
lines=symLines.union(Line[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16])
## Outer slot transformations
## Shaft transformations
## Airgap transformations
## Infinite box
InfiniteBoxDisc(DISCOID=['93.75', '131.25'])
InfiniteBoxDisc['InfiniteBoxDisc'].complete2D(buildingOption='FACES', coordSys=CoordSys['XY1'], linkMesh='LinkMesh')
## Application
ApplicationMagneticDC2D(domain2D=Domain2DPlane(lengthUnit=LengthUnit['MILLIMETER'], depth='_OS_SL'),
                        coilCoefficient=CoilCoefficientAutomatic())
## Physic
## Mechanical sets
MechanicalSetFixed(name='STATOR : Stator Mechanical Set')
MechanicalSetRotation1Axis(name='ROTOR : Rotor Mechanical Set', kinematics=RotatingMultiStatic(),
                           rotationAxis=RotationZAxis(coordSys=CoordSys['XY1'],
                           pivot=['0', '0']))
## Colors
Color(name='CONDUCTOR', code=[255, 0, 0])
Color(name='FLUID', code=[190, 240, 255])
Color(name='SHAFT', code=[168, 168, 168])
Color(name='SHAFT_RING', code=[70, 70, 70])
Color(name='YOKE', code=[100, 100, 100])
Color(name='NORTH_MAGNET', code=[255, 100, 1])
Color(name='SOUTH_MAGNET', code=[255, 200, 69])
Color(name='BAR', code=[255, 200, 69])
Color(name='INSULATOR', code=[255, 255, 190])
Color(name='PHASE_1_POS', code=[255, 0, 0])
Color(name='PHASE_1_NEG', code=[140, 0, 0])
Color(name='PHASE_2_POS', code=[0, 255, 0])
Color(name='PHASE_2_NEG', code=[0, 140, 0])
Color(name='PHASE_3_POS', code=[0, 0, 255])
Color(name='PHASE_3_NEG', code=[0, 0, 140])
Color(name='QUOTE', code=[16, 16, 16])
Color(name='MECHANICAL_DEVICE', code=[44, 44, 44])
Color(name='FERROMAGNETIC_WEDGE', code=[70, 70, 70])
Color(name='HUB', code=[44, 44, 44])
## Materials
Material(name='_U_FB6N',
         propertyBH=PropertyBhMagnetOneDirection(br='0.44', mur='1.354'),
         propertyJE=PropertyJeTLinearFunction(slope='0.0', rhoConstant='1.6E-6', 
                          referenceTemperature=Temperature(temperature='20.0', unit=Unit['CELSIUS_DEGREE']),
                          temperature=Temperature(temperature='20.0', unit=Unit['CELSIUS_DEGREE'])))
Material(name='_U_ST52_IRON',
         propertyBH=PropertyBhNonlinearJmuknee(initialMur='1500.0', js='1.65', knee='0.8'),
         propertyJE=PropertyJeTLinearFunction(slope='0.001', rhoConstant='7.2E-7', 
                          referenceTemperature=Temperature(temperature='20.0', unit=Unit['CELSIUS_DEGREE']),
                          temperature=Temperature(temperature='20.0', unit=Unit['CELSIUS_DEGREE'])),
         propertyLosses=PropertyLossesModifiedBertotti(k1Coefficient=0.0,
                               k2Coefficient=0.0,
                               k3Coefficient=0.0,
                               a1Exponent=0.0,
                               a2Exponent=0.0,
                               a3Exponent=0.0))
# Fluid _B_Air is set to air.
Material(name='U_statorMaterial',
         propertyBH=PropertyBhLinear(mur='5000.0'),
         propertyJE=None,
         propertyLosses=None)
## Regions
airFaces=Face[ALL]
## Shaft regions
SHAFT_Faces=PyOcList(session,Face)
## Shaft location regions
RegionFace(name='_S_FluidRegion : Shaft location : Shaft location', 
           magneticDC2D=MagneticDC2DFaceVacuum(), 
           color=Color['FLUID'], visibility=Visibility['VISIBLE'])
RegionFace['_S_FluidRegion'].mechanicalSet=MechanicalSet['ROTOR']
regionFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[4.993046710549556,1.622339220468474], coordSys=CoordSys['XY1'])
regionFaces=regionFaces.union(face)
regionFaces.assignRegion(region=RegionFace['_S_FluidRegion'])
SHAFT_Faces=SHAFT_Faces.union(regionFaces)
airFaces=airFaces.complement(SHAFT_Faces)
## Magnet regions
magnetFaces=PyOcList(session,Face)
## _IM_MAGNET_1_1 regions
RegionFace(name='_IM_MAGNET_1_1 : _IM_MAGNET_1_1 : _IM_MAGNET_1_1', 
           magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['_U_FB6N']), 
           color=Color['NORTH_MAGNET'], visibility=Visibility['VISIBLE'])
orientRegSurfMaterial(region=RegionFace['_IM_MAGNET_1_1'], 
                      coordSys=CoordSys['_IM_COORDSYS_3'], orientation='Direction', angle='90.0')
RegionFace['_IM_MAGNET_1_1'].mechanicalSet=MechanicalSet['ROTOR']
magnetRegionFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[19.826080281620357,8.071650430162615], coordSys=CoordSys['XY1'])
magnetRegionFaces=magnetRegionFaces.union(face)
magnetRegionFaces.assignRegion(region=RegionFace['_IM_MAGNET_1_1'])
magnetFaces=magnetFaces.union(magnetRegionFaces)
airFaces=airFaces.complement(magnetFaces)
## Inner magnet regions
INNER_MAGNET_Faces=PyOcList(session,Face)
## Yoke regions
RegionFace(name='_IM_YOKE : Yoke : Yoke', 
           magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['_U_ST52_IRON']), 
           color=Color['YOKE'], visibility=Visibility['VISIBLE'])
RegionFace['_IM_YOKE'].mechanicalSet=MechanicalSet['ROTOR']
regionFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[20.20790188473688,10.597525382032426], coordSys=CoordSys['XY1'])
regionFaces=regionFaces.union(face)
symFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[22.577605175767484,3.3043285752375198], coordSys=CoordSys['XY1'])
symFaces=symFaces.union(face)
regionFaces=regionFaces.union(symFaces)
regionFaces.assignRegion(region=RegionFace['_IM_YOKE'])
INNER_MAGNET_Faces=INNER_MAGNET_Faces.union(regionFaces)
## Hole regions
RegionFace(name='_IM_HOLE : Hole : Hole', 
           magneticDC2D=MagneticDC2DFaceVacuum(), 
           color=Color['FLUID'], visibility=Visibility['VISIBLE'])
RegionFace['_IM_HOLE'].mechanicalSet=MechanicalSet['ROTOR']
regionFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[30.72520323304702,11.823282593592914], coordSys=CoordSys['XY1'])
regionFaces=regionFaces.union(face)
face=Face.selectByCoordinates(coordinates=[32.30413715834471,11.85815006801106], coordSys=CoordSys['XY1'])
regionFaces=regionFaces.union(face)
face=Face.selectByCoordinates(coordinates=[11.570868552607335,6.108817073528444], coordSys=CoordSys['XY1'])
regionFaces=regionFaces.union(face)
face=Face.selectByCoordinates(coordinates=[26.251776425694747,17.637482142507633], coordSys=CoordSys['XY1'])
regionFaces=regionFaces.union(face)
symFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[31.806762713359333,8.494584786559878], coordSys=CoordSys['XY1'])
symFaces=symFaces.union(face)
face=Face.selectByCoordinates(coordinates=[33.104641679167976,9.394450482838913], coordSys=CoordSys['XY1'])
symFaces=symFaces.union(face)
face=Face.selectByCoordinates(coordinates=[12.95170188351047,1.8590490634250008], coordSys=CoordSys['XY1'])
symFaces=symFaces.union(face)
face=Face.selectByCoordinates(coordinates=[31.605185151856496,1.1613842382292487], coordSys=CoordSys['XY1'])
symFaces=symFaces.union(face)
regionFaces=regionFaces.union(symFaces)
regionFaces.assignRegion(region=RegionFace['_IM_HOLE'])
INNER_MAGNET_Faces=INNER_MAGNET_Faces.union(regionFaces)
airFaces=airFaces.complement(INNER_MAGNET_Faces)
## Outer slot regions
OUTER_SLOT_Faces=PyOcList(session,Face)
## Yoke regions
RegionFace(name='statorYoke : Yoke : Yoke', 
           magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['U_statorMaterial']), 
           color=Color['YOKE'], visibility=Visibility['VISIBLE'])
RegionFace['statorYoke'].mechanicalSet=MechanicalSet['STATOR']
regionFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[47.0772975566101,15.296341221559896], coordSys=CoordSys['XY1'])
regionFaces=regionFaces.union(face)
regionFaces.assignRegion(region=RegionFace['statorYoke'])
OUTER_SLOT_Faces=OUTER_SLOT_Faces.union(regionFaces)
airFaces=airFaces.complement(OUTER_SLOT_Faces)
## Airgap Region
airgapFaces=PyOcList(session,Face)
## Inner regions
RegionFace(name='_AG_INNER : Inner : Inner', 
           magneticDC2D=MagneticDC2DFaceVacuum(), 
           color=Color['FLUID'], visibility=Visibility['VISIBLE'])
RegionFace['_AG_INNER'].mechanicalSet=MechanicalSet['ROTOR']
## Outer regions
RegionFace(name='_AG_OUTER : Outer : Outer', 
           magneticDC2D=MagneticDC2DFaceVacuum(), 
           color=Color['FLUID'], visibility=Visibility['VISIBLE'])
RegionFace['_AG_OUTER'].mechanicalSet=MechanicalSet['STATOR']
airgapPointSet=Point.selectByCoordinates(coordinates=[36.0,0.0], coordSys=CoordSys['XY1'])
airgapFaceSet=Face.selectByRelation(formule='Face.edge Line.extrema',entities=airgapPointSet)
Fmin=None
Fmax=None
srmin=1e16
srmax=0
for f in airgapFaceSet:
    tP = Point.selectByRelation(formule='inv.Line.extrema inv.Face.edge',entities=f)
    for p in tP:
        coo = p.globalCoordinates
        sr = coo[0]**2+coo[1]**2+coo[2]**2
        if sr > srmax:
            srmax=sr
            Fmax=f
        if sr < srmin:
            srmin=sr
            Fmin=f
airgapFaceSet = [Fmin, Fmax]
face=airgapFaceSet[0]
face.assignRegion(region=RegionFace['_AG_INNER'])
airFaces=airFaces.complement(face)
face=airgapFaceSet[1]
face.assignRegion(region=RegionFace['_AG_OUTER'])
airFaces=airFaces.complement(face)
## Infinite box regions
RegionFace['INFINITE'].mechanicalSet=MechanicalSet['STATOR']
infiniteFaces=Face.selectByRelation(formule='Face.region',entities=RegionFace['INFINITE'])
RegionFace['INFINITE'].magneticDC2D=MagneticDC2DFaceVacuum()
airFaces=airFaces.complement(infiniteFaces)
## Air regions
Finf=PyOcList(pyEntity=Face)
Fsup=PyOcList(pyEntity=Face)
r=0.036000000000000004
rr=r**2
for f in airFaces:
    tP = Point.selectByRelation(formule='inv.Line.extrema inv.Face.edge',entities=f)
    coo = tP[0].globalCoordinates
    pr = coo[0]**2+coo[1]**2
    if pr >= rr:
        Fsup.add(f)
    else:
        Finf.add(f)
faceSetTab = [Finf, Fsup]
rotorAirFaceSet=faceSetTab[0]
statoAirFaceSet=faceSetTab[1]
## Air regions
RegionFace(name='AIR_ROTOR : Air : Air', 
           magneticDC2D=MagneticDC2DFaceVacuum(), 
           color=Color['FLUID'], visibility=Visibility['VISIBLE'])
RegionFace['AIR_ROTOR'].mechanicalSet=MechanicalSet['ROTOR']
if len(rotorAirFaceSet)>0 : rotorAirFaceSet.assignRegion(region=RegionFace['AIR_ROTOR'])
## Air regions
RegionFace(name='AIR_STATOR : Air : Air', 
           magneticDC2D=MagneticDC2DFaceVacuum(), 
           color=Color['FLUID'], visibility=Visibility['VISIBLE'])
RegionFace['AIR_STATOR'].mechanicalSet=MechanicalSet['STATOR']
if len(statoAirFaceSet)>0 : statoAirFaceSet.assignRegion(region=RegionFace['AIR_STATOR'])
## Mesh
## Mesh
## Mesh - General
AidedMesh[1].aidedMeshState=AidedMeshActivated(meshPoint=MeshPointAssigned(type=MeshPointDynamic()),
                                               meshDeviation=MeshDeviationAssignedExcludeIB(type=MeshDeviationExcludeIBRelative(value=0.1)),
                                               meshRelaxation=MeshRelaxation(lineMeshRelaxation=LineMeshRelaxationAssigned(type=LineMeshRelaxationHigh()),
                                                                             faceMeshRelaxation=FaceMeshRelaxationAssigned(type=FaceMeshRelaxationHigh())))
RelaxFaceInactive(name='INACTIVFACERELAXATION : Inactive face relaxation', color=Color['Turquoise'])
RelaxLineInactive(name='INACTIVLINERELAXATION : Inactive line relaxation', color=Color['Turquoise'])
## Mesh - Infinite
infiniteFaces=Face.selectByRelation(formule='Face.region',entities=RegionFace['INFINITE'])
infiniteFaces.meshGenerator=None
infiniteFaces.relaxation=RelaxFace['INACTIVFACERELAXATION']
infiniteLines=Line.selectByRelation(formule='inv.Face.edge',entities=infiniteFaces)
infiniteLines.relaxation=RelaxLine['INACTIVLINERELAXATION']
MeshPoint(name='INFINITEMESHPOINT : Infinite box mesh - Point discretization', lengthUnit=LengthUnit['MILLIMETER'], value='12.5', color=Color['White'])
infinitePoints=Point.selectByRelation(formule='inv.Line.extrema',entities=infiniteLines)
if len(infinitePoints)>0 : infinitePoints.mesh=MeshPoint['INFINITEMESHPOINT']
## Mesh - Airgap
AidedMesh[1].aidedMeshState=AidedMeshActivated(meshPoint=MeshPointAssigned(type=MeshPointDynamic()),
                                               meshDeviation=MeshDeviationAssignedExcludeIB(type=MeshDeviationExcludeIBRelative(value=0.1)),
                                               meshRelaxation=MeshRelaxation(lineMeshRelaxation=LineMeshRelaxationAssigned(type=LineMeshRelaxationHigh()),
                                                                             faceMeshRelaxation=FaceMeshRelaxationAssigned(type=FaceMeshRelaxationHigh())))
airgapFaces=Face.selectByRelation(formule='Face.region',entities=RegionFace['_AG_INNER','_AG_OUTER'])
airgapFaces.relaxation=RelaxFace['INACTIVFACERELAXATION']
airgapLines=Line.selectByRelation(formule='inv.Face.edge',entities=airgapFaces)
airgapLine1=Line.selectByCoordinates(coordinates=[28.922357548904376,21.013322769455918])
airgapLines=airgapLines.complement(airgapLine1)
airgapLine2=Line.selectByCoordinates(coordinates=[29.326866046091844,21.30721539560215])
airgapLines=airgapLines.complement(airgapLine2)
airgapLines.mesh=None
airgapLines.relaxation=RelaxLine['INACTIVLINERELAXATION']
MeshPoint(name='AIRGAPMESHPOINT : Airgap mesh - Point discretization', lengthUnit=LengthUnit['MILLIMETER'], value='1.4999999999999893', color=Color['White'])
airgapPoints=Point.selectByRelation(formule='inv.Line.extrema',entities=airgapLines)
if len(airgapPoints)>0 : airgapPoints.mesh=MeshPoint['AIRGAPMESHPOINT']
MeshLineRelativeDeviation(name='MESHLINE_DEFLR : Airgap mesh - Line deflection', color=Color['White'], relativeDeviationValue=0.1)
advanceMode()
ListeLineSegment = []
for i in Line[ALL] : 
    if int(i.coefficients[0]) == 1 :
        ListeLineSegment.append(i)
advanceMode()
ListeLineRegions=Line.selectByRelation(formule='inv.Face.edge Face.region',entities=RegionFace['_AG_INNER','_AG_OUTER'])
ListeInter = [ e for e in ListeLineRegions if not e in ListeLineSegment]
for e in ListeInter :
    res = e.computeLengthLines()
    if ( res[0] < 2*float(MeshPoint['AIRGAPMESHPOINT'].value)/1000 ) :
        e.mesh=MeshLine['MESHLINE_DEFLR']
## Mesh - Stator
RelaxFaceUser(name='STATORTOOTHFACERELAXATION : Stator tooth mesh - Face relaxation', color=Color['Turquoise'], r=0.25)
RelaxLineUser(name='STATORTOOTHLINERELAXATION : Stator tooth mesh - Line relaxation', color=Color['Turquoise'], r=0.15)
yokeLine=Line.selectByCoordinates(coordinates=[62.4,0.0])
yokeLine.relaxation=RelaxLine['STATORTOOTHLINERELAXATION']
meshFaces()
generateSecondOrderElements()
## Mesh wires
with open('.\\data\\meshMetrics.properties', 'w') as meshFile:
    meshFile.write("nbNodes=" + str(len(Node[ALL])) + "\n")
    meshFile.write("nbFaces=" + str(len(FaceElement[ALL])) + "\n")
## Init pre_processing timer
pre_processing_timer_end=time.time()
with open(".\\data\\steps.properties", "a") as ftime:
   ftime.write("pre_processing=" + str(pre_processing_timer_end - pre_processing_timer_start) + "\n")
## Init solving timer
solving_timer_start=time.time()
## Solving
SolvingOptions['SOLVING_OPTIONS'].newtonRaphsonParameters=ParametersNewtonRaphson(precisionType=ParametersNewtonRaphsonThresholdGlobal(precision=1.0E-4,
                                                                                                                                       maximumIterationNumber=100,
                                                                                                                                       looseParams=ParametersNewtonRaphsonThresholdLoosenessDeactivated(),
                                                                                                                                       strengtheningParams=ParametersNewtonRaphsonThresholdStrengtheningDeactivated()),
                                                                                  stopSolve='stopTransientSolving',
                                                                                  relaxationFactorComputationMethod=ParametersNewtonRaphsonRelaxationFactorComputationMethodAutomatic())
Scenario(name='Scenario_1', adaptive=InactivatedAdaptive())
Scenario['Scenario_1'].solve(projectName='PROJECT_POS_INIT.FLU')
## Init solving timer
solving_timer_end=time.time()
with open(".\\data\\steps.properties", "a") as ftime:
   ftime.write("solving=" + str(solving_timer_end - solving_timer_start) + "\n")
## Init post_process timer
post_process_timer_start=time.time()
## Post processing
PathArcCenterAngle(name='airgapPath', pathDiscretization=IntervalPathDiscretization(intervalNumber=1800), regionFace='_AG_OUTER', color=Color['White'],
                   visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_POLAR'], centerCoord=['0','0'], angle=['0','36.0'], radius='_IM_OD/2+(_OS_ID/2-_IM_OD/2)*0.75')
CompoundPath(name='airgapPath', paths=[Path['airgapPath']], color=Color['Turquoise'], visibility=Visibility['VISIBLE'])
cleanInvalidPaths()
SpatialCurve(name='CURVE_INDUCTION_NORMAL_AIRGAP_VS_POSITION', compoundPath=CompoundPath['airgapPath'], formula=['B*N'])
CurveVariation2D['CURVE_INDUCTION_NORMAL_AIRGAP_VS_POSITION'].exportTXT(txtFile='.\\data\\CURVE_INDUCTION_NORMAL_AIRGAP_VS_POSITION.txt', mode='replace')
SpectrumAnalysis(curve=Curve2d['CURVE_INDUCTION_NORMAL_AIRGAP_VS_POSITION'], component=Curve2d['CURVE_INDUCTION_NORMAL_AIRGAP_VS_POSITION'].y[0].axisLabel, cycle=HalfCycleNormalSymmetry(),
                 numberHarmonics=15, computeDCComponent=NonContinue(), scaleDecibel=FirstHarmonic(firstHarmonicValue=100.0),
                 nameRebuiltCurve='CURVE_INDUCTION_NORMAL_AIRGAP_VS_POSITION_REBUILT', nameFourierTransform='SPECTRUM_FLUX_DENSITY_AIRGAP')
CurveVariation2D['SPECTRUM_FLUX_DENSITY_AIRGAP'].exportTXT(txtFile='.\\data\\SPECTRUM_FLUX_DENSITY_AIRGAP.txt', mode='replace')
## Init post_process timer
post_process_timer_end=time.time()
with open(".\\data\\steps.properties", "a") as ftime:
   ftime.write("post_process=" + str(post_process_timer_end - post_process_timer_start) + "\n")
saveProject()
