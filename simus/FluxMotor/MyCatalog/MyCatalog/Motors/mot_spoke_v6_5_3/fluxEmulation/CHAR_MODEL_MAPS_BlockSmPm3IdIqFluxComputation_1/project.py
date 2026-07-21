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
PeriodicityNumberZaxis(physicalType=PeriodicityAnticyclicType(), repetitionNumber='2', domainOriginAngle='0.0')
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
ParameterGeom(name='_AG_L : Airgap length (thickness)', expression='0.999999999999994')
ParameterGeom['_IM_OD'].expression='_OS_ID-2*_AG_L'
ParameterGeom['_IM_SL'].expression='_OS_SL'
## Relative epsilon
startMacroTransaction()
GeomMeshOptions[1].geomRelativeEpsilon=2.972518302360169E-6
GeomMeshOptions[1].meshRelativeEpsilon=2.972518302360169E-6
endMacroTransaction()
## Motor geometry
## Inner magnet unit parameters
ParameterGeom(name='_IM_ul : ul', expression='1.0')
ParameterGeom(name='_IM_ua : ua', expression='1.0')
ParameterGeom(name='_IM_uv : uv', expression='1.0')
ParameterGeom(name='_IM_u1 : u1', expression='1.0')
## Inner magnet user parameters
## Inner magnet internal formulas
ParameterGeom(name='_IM_OR : Outer radius', expression='_IM_OD/2')
ParameterGeom(name='_IM_IR : Inner radius', expression='_IM_ID/2')
ParameterGeom(name='_IM_VE : Half angle of sector', expression='(180*_IM_uv)/_IM_PN')
ParameterGeom(name='_IM_GEOM_ABSOLUTE_EPSILON : Geometric absolute epsilon', expression='0.00110349112062*_IM_ul')
## Inner magnet geometry
CoordSysCartesian(name='_IM_CART : Inner magnet - Reference cartesian coordinate system', parentCoordSys=GlobalUnits(lengthUnit=LengthUnit['MILLIMETER'], angleUnit=AngleUnit['DEGREE']), 
                  origin=['0.0', '0.0'], rotationAngles=RotationAngles(angleZ='_VS'),
                  visibility=Visibility['VISIBLE'])
CoordSysCylindrical(name='_IM_POLAR : Inner magnet - Reference polar coordinate system', parentCoordSys=GlobalUnits(lengthUnit=LengthUnit['MILLIMETER'], angleUnit=AngleUnit['DEGREE']),
                    origin=['0.0', '0.0'], rotationAngles=RotationAngles(angleZ='_VS'),
                    visibility=Visibility['VISIBLE'])
CoordSysCartesian(name='_IM_sym_cart : Inner magnet - Symmetric cartesian coordinate system', parentCoordSys=Local(coordSys=CoordSys['_IM_CART']), 
                  origin=['0.0', '0.0'], rotationAngles=RotationAngles(angleZ='180.0/_IM_PN'),
                  visibility=Visibility['VISIBLE'])
CoordSysCylindrical(name='_IM_sym_polar : Inner magnet - Symmetric polar coordinate system', parentCoordSys=Local(coordSys=CoordSys['_IM_POLAR']),
                    origin=['0.0', '0.0'], rotationAngles=RotationAngles(angleZ='180.0/_IM_PN'),
                    visibility=Visibility['VISIBLE'])
CoordSysCartesian(name='_IM_COORDSYS_3 : Inner magnet - Polarization coordinate system', parentCoordSys=Local(coordSys=CoordSys['_IM_sym_cart']), 
                  origin=['0*_IM_ul', '0*_IM_ul'], rotationAngles=RotationAngles(angleZ='0*_IM_uv'),
                  visibility=Visibility['VISIBLE'])
## Points
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['32.75*_IM_ul', '3.5*_IM_ul'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['32.75*_IM_ul', '0*_IM_ul'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['13.75*_IM_ul', '3.5*_IM_ul'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['13.75*_IM_ul', '0.75*_IM_ul'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['13.75*_IM_ul', '0*_IM_ul'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['12.2271051612*_IM_ul', '0.748598275174*_IM_ul'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['11.9549080566*_IM_ul', '2.67257803581*_IM_ul'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['12.7793779191*_IM_ul', '3.5*_IM_ul'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['33*_IM_ul', '3.5*_IM_ul'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['34.9687979731*_IM_ul', '1.47755484393*_IM_ul'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['35.4683522299*_IM_ul', '1.49866277028*_IM_ul'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_polar'],
                 uvw=['_IM_OR', '_IM_VE'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['32.2861102518*_IM_ul', '6.82693817255*_IM_ul'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['31.3848650377*_IM_ul', '10.1975608144*_IM_ul'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['27.5806389726*_IM_ul', '8.96149283687*_IM_ul'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_cart'],
                 uvw=['33*_IM_ul', '0*_IM_ul'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_sym_polar'],
                 uvw=['_IM_OR', '0*_IM_uv'], nature=Nature['STANDARD'])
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
                  coordSys=CoordSys['_IM_sym_polar'], pivotCoord=['0*_IM_ul', '0*_IM_uv'],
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
                  coordSys=CoordSys['_IM_sym_polar'], pivotCoord=['0*_IM_ul', '0*_IM_uv'],
                  defPoint=[Point[11], Point[12]], nature=Nature['STANDARD'])
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_IM_sym_polar'], pivotCoord=['0*_IM_ul', '0*_IM_uv'],
                  defPoint=[Point[13], Point[14]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[15], Point[13]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[16], Point[9]], nature=Nature['STANDARD'])
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_IM_sym_polar'], pivotCoord=['0*_IM_ul', '0*_IM_uv'],
                  defPoint=[Point[17], Point[11]], nature=Nature['STANDARD'])
## Outer slot unit parameters
ParameterGeom(name='_OS_ul : ul', expression='1.0')
ParameterGeom(name='_OS_ua : ua', expression='1.0')
ParameterGeom(name='_OS_uv : uv', expression='1.0')
ParameterGeom(name='_OS_u1 : u1', expression='1.0')
## Outer slot user parameters
ParameterGeom(name='_OS_HS : Slot height', expression='21.2')
ParameterGeom(name='_OS_WT : Tooth width', expression='8.0')
ParameterGeom(name='_OS_HO : Height of slot opening', expression='3.2')
ParameterGeom(name='_OS_WO : Width of slot opening', expression='7.0')
ParameterGeom(name='_OS_R : Slot bottom radius', expression='57.7')
ParameterGeom(name='_OS_V : Undercut angle of stator tooth tip', expression='0.0')
## Outer slot internal formulas
ParameterGeom(name='_OS_OR : Outer radius', expression='_OS_OD/2')
ParameterGeom(name='_OS_IR : Inner radius', expression='_OS_ID/2')
ParameterGeom(name='_OS_VE : Half angle of sector', expression='(180*_OS_uv)/_OS_SN')
ParameterGeom(name='_OS_X1 : y-coordinate of P1', expression='_OS_IR*Cosd(Asind(_OS_WO/2/_OS_IR))')
ParameterGeom(name='_OS_Y1 : x-coordinate of P1', expression='_OS_WO/2')
ParameterGeom(name='_OS_X2 : y-coordinate of P2', expression='_OS_X1+_OS_HO')
ParameterGeom(name='_OS_Y2 : x-coordinate of P2', expression='_OS_WO/2')
ParameterGeom(name='_OS_X3a : y-coordinate of P3 (intermediary parameter)', expression='Sqrt(_OS_X2**2+_OS_Y2**2)*Cosd(_OS_VE-Atan2d(_OS_Y2,_OS_X2))')
ParameterGeom(name='_OS_Y3a : x-coordinate of P3 (intermediary parameter)', expression='Sqrt(_OS_X2**2+_OS_Y2**2)*Sind(_OS_VE-Atan2d(_OS_Y2,_OS_X2))')
ParameterGeom(name='_OS_X3b : y-coordinate of P3 (intermediary parameter)', expression='(_OS_WT/2-_OS_Y3a)/(-Tand(90*_OS_uv-_OS_VE-_OS_V))+_OS_X3a')
ParameterGeom(name='_OS_X3 : y-coordinate of P3', expression='Sqrt(_OS_X3b**2+(_OS_WT/2)**2)*Cosd(_OS_VE-Atan2d(_OS_WT/2,_OS_X3b))')
ParameterGeom(name='_OS_Y3 : x-coordinate of P3', expression='Sqrt(_OS_X3b**2+(_OS_WT/2)**2)*Sind(_OS_VE-Atan2d(_OS_WT/2,_OS_X3b))')
ParameterGeom(name='_OS_X5 : y-coordinate of P5', expression='_OS_X1+_OS_HS')
ParameterGeom(name='_OS_Y5 : x-coordinate of P5', expression='0*_OS_ul')
ParameterGeom(name='_OS_X4C5 : y-coordinate of P4C5', expression='_OS_X1+_OS_HS-_OS_R')
ParameterGeom(name='_OS_Y4C5 : x-coordinate of P4C5', expression='0*_OS_ul')
ParameterGeom(name='_OS_K1 : Second order equation 1st coefficient (X4)', expression='1+Tand(_OS_VE)**2')
ParameterGeom(name='_OS_K2 : Second order equation 2nd coefficient (X4)', expression='(-2)*(_OS_X4C5+(Tand(_OS_VE)*_OS_WT)/2/Cosd(_OS_VE))')
ParameterGeom(name='_OS_K3 : Second order equation 3rd coefficient (X4)', expression='_OS_X4C5**2-_OS_R**2+(_OS_WT/2/Cosd(_OS_VE))**2')
ParameterGeom(name='_OS_X4 : y-coordinate of P4', expression='(-_OS_K2+Sqrt(_OS_K2**2-4*_OS_K1*_OS_K3))/2/_OS_K1')
ParameterGeom(name='_OS_Y4 : x-coordinate of P4', expression='Tand(_OS_VE)*_OS_X4-_OS_WT/2/Cosd(_OS_VE)')
ParameterGeom(name='_OS_X6 : y-coordinate of P6', expression='Sqrt(_OS_X4**2+_OS_Y4**2)*Cosd(_OS_VE)')
ParameterGeom(name='_OS_Y6 : x-coordinate of P6', expression='Sqrt(_OS_X4**2+_OS_Y4**2)*Sind(_OS_VE)')
ParameterGeom(name='_OS_X7 : y-coordinate of P7', expression='Sqrt(_OS_X3**2+_OS_Y3**2)*Cosd(_OS_VE)')
ParameterGeom(name='_OS_Y7 : x-coordinate of P7', expression='Sqrt(_OS_X3**2+_OS_Y3**2)*Sind(_OS_VE)')
ParameterGeom(name='_OS_ASa : Elementary area (trapezes)', expression='(_OS_WO/2+_OS_Y3)*(_OS_X3-_OS_X2)+(_OS_Y3+_OS_Y4)*(_OS_X4-_OS_X3)')
ParameterGeom(name='_OS_V1 : Angle between 5 et 4 centered on PT4C5', expression='Acosd((_OS_X4-(_OS_X5-_OS_R))/_OS_R)')
ParameterGeom(name='_OS_ASb : Elementary area (arc)', expression='((_OS_R**2*_OS_V1)/_OS_uv*Pi())/180-(_OS_R**2*Sind(2*_OS_V1))/2')
ParameterGeom(name='_OS_AS : Slot area', expression='_OS_ASa+_OS_ASb')
ParameterGeom(name='_OS_K : Coefficient for computing WC & HTC', expression='Sqrt((2*_OS_Y3)**2-4*Tand(_OS_VE)*((_OS_Y3+_OS_Y2)*(_OS_X3-_OS_X2)-_OS_AS/2))')
ParameterGeom(name='_OS_HTC : Height of the upper layer', expression='((-2)*_OS_Y3+_OS_K)/2/Tand(_OS_VE)')
ParameterGeom(name='_OS_WC : Width of one layer (Mean value)', expression='2*(_OS_Y3+_OS_HTC*Tand(_OS_VE))')
ParameterGeom(name='_OS_XI1 : y-coordinate of Pi1', expression='_OS_X2')
ParameterGeom(name='_OS_YI1 : x-coordinate of Pi1', expression='0*_OS_ul')
ParameterGeom(name='_OS_XI2 : y-coordinate of Pi2', expression='_OS_X3+_OS_HTC')
ParameterGeom(name='_OS_YI2 : x-coordinate of Pi2', expression='_OS_WC/2')
ParameterGeom(name='_OS_XI3 : y-coordinate of Pi3', expression='_OS_X3+_OS_HTC')
ParameterGeom(name='_OS_YI3 : x-coordinate of Pi3', expression='0*_OS_ul')
## Outer slot geometry
CoordSysCartesian(name='_OS_CART : Outer slot - Reference cartesian coordinate system', parentCoordSys=GlobalUnits(lengthUnit=LengthUnit['MILLIMETER'], angleUnit=AngleUnit['DEGREE']), 
                  origin=['0.0', '0.0'], rotationAngles=RotationAngles(angleZ='_VS'),
                  visibility=Visibility['VISIBLE'])
CoordSysCylindrical(name='_OS_POLAR : Outer slot - Reference polar coordinate system', parentCoordSys=GlobalUnits(lengthUnit=LengthUnit['MILLIMETER'], angleUnit=AngleUnit['DEGREE']),
                    origin=['0.0', '0.0'], rotationAngles=RotationAngles(angleZ='_VS'),
                    visibility=Visibility['VISIBLE'])
CoordSysCartesian(name='_OS_sym_cart : Outer slot - Symmetric cartesian coordinate system', parentCoordSys=Local(coordSys=CoordSys['_OS_CART']), 
                  origin=['0.0', '0.0'], rotationAngles=RotationAngles(angleZ='180.0/_OS_SN'),
                  visibility=Visibility['VISIBLE'])
CoordSysCylindrical(name='_OS_sym_polar : Outer slot - Symmetric polar coordinate system', parentCoordSys=Local(coordSys=CoordSys['_OS_POLAR']),
                    origin=['0.0', '0.0'], rotationAngles=RotationAngles(angleZ='180.0/_OS_SN'),
                    visibility=Visibility['VISIBLE'])
## Points
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_sym_cart'],
                 uvw=['_OS_X4', '_OS_Y4'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_sym_cart'],
                 uvw=['_OS_X6', '_OS_Y6'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_sym_cart'],
                 uvw=['_OS_X5', '_OS_Y5'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_sym_cart'],
                 uvw=['_OS_XI2', '_OS_YI2'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_sym_cart'],
                 uvw=['_OS_X3', '_OS_Y3'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_sym_cart'],
                 uvw=['_OS_X7', '_OS_Y7'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_sym_cart'],
                 uvw=['_OS_X1', '_OS_Y1'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_sym_cart'],
                 uvw=['_OS_X2', '_OS_Y2'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_sym_polar'],
                 uvw=['_OS_IR', '_OS_VE'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_sym_cart'],
                 uvw=['_OS_XI3', '_OS_YI3'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_sym_cart'],
                 uvw=['_OS_XI1', '_OS_YI1'], nature=Nature['STANDARD'])
## Lines
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_OS_sym_polar'], pivotCoord=['0*_OS_ul', '0*_OS_uv'],
                  defPoint=[Point[18], Point[19]], nature=Nature['STANDARD'])
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_OS_sym_cart'], pivotCoord=['_OS_X4C5', '_OS_Y4C5'],
                  defPoint=[Point[20], Point[18]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[21], Point[18]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[22], Point[21]], nature=Nature['STANDARD'])
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_OS_sym_polar'], pivotCoord=['0*_OS_ul', '0*_OS_uv'],
                  defPoint=[Point[22], Point[23]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[24], Point[25]], nature=Nature['STANDARD'])
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_OS_sym_polar'], pivotCoord=['0*_OS_ul', '0*_OS_uv'],
                  defPoint=[Point[24], Point[26]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[25], Point[22]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[21], Point[27]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[27], Point[28]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[28], Point[25]], nature=Nature['STANDARD'])
LineSegment(color=Color['White'], visibility=Visibility['VISIBLE'],
            defPoint=[Point[20], Point[27]], nature=Nature['STANDARD'])
## Shaft unit parameters
ParameterGeom(name='_S_ul : ul', expression='1.0')
ParameterGeom(name='_S_ua : ua', expression='1.0')
ParameterGeom(name='_S_uv : uv', expression='1.0')
ParameterGeom(name='_S_u1 : u1', expression='1.0')
## Shaft user parameters
## Shaft internal formulas
ParameterGeom(name='_S_V : V', expression='(_S_uv*360)/_IM_PN')
ParameterGeom(name='_S_X1 : X1', expression='0')
ParameterGeom(name='_S_Y1 : Y1', expression='0')
ParameterGeom(name='_S_X2 : X2', expression='_IM_ID/2')
ParameterGeom(name='_S_X3 : X3', expression='_S_X2*Cosd(_S_V)')
ParameterGeom(name='_S_Y3 : Y3', expression='_S_X2*Sind(_S_V)')
## Shaft geometry
## Points
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_CART'],
                 uvw=['_S_X2', '_S_Y1'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_IM_CART'],
                 uvw=['_S_X3', '_S_Y3'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['XY1'],
                 uvw=['0.0', '0.0'], nature=Nature['STANDARD'])
## Lines
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_IM_CART'], pivotCoord=['_S_X1', '_S_Y1'],
                  defPoint=[Point[29], Point[30]], nature=Nature['STANDARD'])
## Lamination unit parameters
ParameterGeom(name='_L_ul : ul', expression='1.0')
ParameterGeom(name='_L_ua : ua', expression='1.0')
ParameterGeom(name='_L_uv : uv', expression='1.0')
ParameterGeom(name='_L_u1 : u1', expression='1.0')
## Lamination user parameters
## Lamination internal formulas
ParameterGeom(name='_L_V : V', expression='(_L_uv*360)/_OS_SN')
ParameterGeom(name='_L_X1 : X1', expression='0')
ParameterGeom(name='_L_Y1 : Y1', expression='0')
ParameterGeom(name='_L_X2 : X2', expression='_OS_OD/2')
ParameterGeom(name='_L_Y2 : Y2', expression='0')
ParameterGeom(name='_L_X3 : X3', expression='_OS_OD/2+_L_EX')
ParameterGeom(name='_L_X4 : X4', expression='_L_X3*Cosd(_L_V)')
ParameterGeom(name='_L_Y4 : Y4', expression='_L_X3*Sind(_L_V)')
ParameterGeom(name='_L_X5 : X5', expression='_L_X2*Cosd(_L_V)')
ParameterGeom(name='_L_Y5 : Y5', expression='_L_X2*Sind(_L_V)')
## Lamination geometry
## Points
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_CART'],
                 uvw=['_L_X3', '_L_Y2'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_CART'],
                 uvw=['_L_X4', '_L_Y4'], nature=Nature['STANDARD'])
## Lines
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_OS_CART'], pivotCoord=['_L_X1', '_L_Y1'],
                  defPoint=[Point[32], Point[33]], nature=Nature['STANDARD'])
## Airgap unit parameters
ParameterGeom(name='_AG_ul : ul', expression='1.0')
ParameterGeom(name='_AG_ua : ua', expression='1.0')
ParameterGeom(name='_AG_uv : uv', expression='1.0')
ParameterGeom(name='_AG_u1 : u1', expression='1.0')
## Airgap user parameters
## Airgap internal formulas
ParameterGeom(name='_AG_V : V', expression='(_AG_uv*360)/_IM_PN')
ParameterGeom(name='_AG_X0 : X0', expression='0')
ParameterGeom(name='_AG_Y0 : Y0', expression='0')
ParameterGeom(name='_AG_X1 : X1', expression='_IM_OD/2')
ParameterGeom(name='_AG_Y1 : Y1', expression='0')
ParameterGeom(name='_AG_X2 : X2', expression='_IM_OD/2*Cosd(_AG_V)')
ParameterGeom(name='_AG_Y2 : Y2', expression='_IM_OD/2*Sind(_AG_V)')
ParameterGeom(name='_AG_X4 : X4', expression='_OS_ID/2*Cosd(_AG_V)')
ParameterGeom(name='_AG_Y4 : Y4', expression='_OS_ID/2*Sind(_AG_V)')
ParameterGeom(name='_AG_X3 : X3', expression='_OS_ID/2')
ParameterGeom(name='_AG_Y3 : Y3', expression='0')
ParameterGeom(name='_AG_X5 : X5', expression='(_IM_OD+_OS_ID)/4')
ParameterGeom(name='_AG_Y5 : Y5', expression='0')
ParameterGeom(name='_AG_X6 : X6', expression='(_IM_OD+_OS_ID)/4*Cosd(_AG_V)')
ParameterGeom(name='_AG_Y6 : Y6', expression='(_IM_OD+_OS_ID)/4*Sind(_AG_V)')
## Airgap geometry
## Points
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_CART'],
                 uvw=['_AG_X5', '_AG_Y5'], nature=Nature['STANDARD'])
PointCoordinates(color=Color['White'], visibility=Visibility['VISIBLE'], coordSys=CoordSys['_OS_CART'],
                 uvw=['_AG_X6', '_AG_Y6'], nature=Nature['STANDARD'])
## Lines
LineArcPivotCoord(color=Color['White'], visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['_OS_CART'], pivotCoord=['_AG_X0', '_AG_Y0'],
                  defPoint=[Point[34], Point[35]], nature=Nature['STANDARD'])
## Inner magnet transformations
TransfSymmetryLine2PT(name='_IM_magnetSym : Inner magnet - Symetry', coordSys=CoordSys['_IM_sym_polar'],
                      firstPoint=['0.0', '0.0' , '0'], secondPoint=['100.0', '0.0' , '0'])
sym=Line[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16].propagate(transformation=Transf['_IM_magnetSym'], repetitionNumber=1)
symLines=sym.get('lines')
lines=symLines.union(Line[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16])
TransfRotation3AnglesPivotCoord(name='_IM_magnetRot : Inner magnet - Propagation', coordSys=CoordSys['_IM_POLAR'],
                                pivotCoord=['0.0', '0.0' , '0'], rotationAngles=RotationAngles(angleZ='36.0'))
lines.propagate(transformation=Transf['_IM_magnetRot'], repetitionNumber=4)
## Outer slot transformations
TransfSymmetryLine2PT(name='_OS_Slot_sym : Outer slot - Symmetry', coordSys=CoordSys['_OS_sym_polar'],
                      firstPoint=['0.0', '0.0' , '0'], secondPoint=['100.0', '0.0' , '0'])
sym=Line[17,18,19,20,21,22,23,24,25,26,27,28].propagate(transformation=Transf['_OS_Slot_sym'], repetitionNumber=1)
symLines=sym.get('lines')
lines=symLines.union(Line[17,18,19,20,21,22,23,24,25,26,27,28])
TransfRotation3AnglesPivotCoord(name='_OS_slotRot : Outer slot - Propagation', coordSys=CoordSys['_OS_POLAR'],
                                pivotCoord=['0.0', '0.0' , '0'], rotationAngles=RotationAngles(angleZ='29.999999999999996'))
lines.propagate(transformation=Transf['_OS_slotRot'], repetitionNumber=5)
## Shaft transformations
TransfRotation3AnglesPivotCoord(name='_S_shaftRot : Shaft - Propagation', coordSys=CoordSys['_IM_POLAR'],
                                pivotCoord=['0.0', '0.0' , '0'], rotationAngles=RotationAngles(angleZ='36.0'))
Line[29].propagate(transformation=Transf['_S_shaftRot'], repetitionNumber=4)
## Lamination transformations
TransfRotation3AnglesPivotCoord(name='_L_laminationRot : Lamination - Propagation', coordSys=CoordSys['_OS_POLAR'],
                                pivotCoord=['0.0', '0.0' , '0'], rotationAngles=RotationAngles(angleZ='29.999999999999996'))
Line[30].propagate(transformation=Transf['_L_laminationRot'], repetitionNumber=5)
## Airgap transformations
TransfRotation3AnglesPivotCoord(name='_AG_airgapRot : Airgap - Propagation', coordSys=CoordSys['_OS_POLAR'],
                                pivotCoord=['0.0', '0.0' , '0'], rotationAngles=RotationAngles(angleZ='36.0'))
Line[31].propagate(transformation=Transf['_AG_airgapRot'], repetitionNumber=4)
## Infinite box
InfiniteBoxDisc(DISCOID=['(_OS_OD+2*_L_EX)*0.75', '(_OS_OD+2*_L_EX)*1.05'])
InfiniteBoxDisc['InfiniteBoxDisc'].complete2D(buildingOption='FACES', coordSys=CoordSys['XY1'], linkMesh='LinkMesh')
## Application
ApplicationMagneticDC2D(domain2D=Domain2DPlane(lengthUnit=LengthUnit['MILLIMETER'], depth='_OS_SL'),
                        coilCoefficient=CoilCoefficientAutomatic())
## Parameters for physic
VariationParameterPilot(name='TEMP_MAGNET : Magnet temperature during the test (Tmag)', referenceValue=20.0)
VariationParameterPilot(name='TEMP_MAGNET_PILOT : Magnet temperature during the test (Tmag)', referenceValue=20.0)
## Physic
## Mechanical sets
MechanicalSetFixed(name='STATOR : Stator Mechanical Set')
MechanicalSetRotation1Axis(name='ROTOR : Rotor Mechanical Set', kinematics=RotatingMultiStatic(),
                           rotationAxis=RotationZAxis(coordSys=CoordSys['XY1'],
                           pivot=['0', '0']))
## Circuit
CurrentStrandedCoil(name='PHASE_1_PP_1 : Phase 1 pp 1 - Coil conductor', rmsModulus='0')
CurrentStrandedCoil(name='PHASE_2_PP_1 : Phase 2 pp 1 - Coil conductor', rmsModulus='0')
CurrentStrandedCoil(name='PHASE_3_PP_1 : Phase 3 pp 1 - Coil conductor', rmsModulus='0')
## Winding turn parameter
VariationParameterPilot(name='TURNS : Number of turns per coil', referenceValue=56.0)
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
Material(name='_U_M400_50A',
         propertyBH=PropertyBhNonlinearJmuknee(initialMur='16460.0', js='2.03', knee='4.018'),
         propertyJE=None,
         propertyLosses=PropertyLossesModifiedBertotti(k1Coefficient=181.0,
                               k2Coefficient=1.44,
                               k3Coefficient=1.0E-8,
                               a1Exponent=2.0,
                               a2Exponent=2.0,
                               a3Exponent=1.5))
Material(name='_B_Copper',
         propertyBH=PropertyBhLinear(mur='1.0'),
         propertyJE=PropertyJeTLinearFunction(slope='0.00393', rhoConstant='1.724E-8', 
                          referenceTemperature=Temperature(temperature='20.0', unit=Unit['CELSIUS_DEGREE']),
                          temperature=Temperature(temperature='20.0', unit=Unit['CELSIUS_DEGREE'])))
Material['_U_FB6N'].propertyBH=PropertyBhMagnetOneDirection(br='0.44*(1+(-0.001)*(TEMP_MAGNET_PILOT-20.0))', mur='1.354')
Material['_U_FB6N'].propertyJE=PropertyJeTLinearFunction(slope='0.0',
                                                          rhoConstant='1.6E-6',
                                                          referenceTemperature=Temperature(temperature='20.0',
                                                                                           unit=Unit['CELSIUS_DEGREE']),
                                                          temperature=Temperature(temperature='TEMP_MAGNET_PILOT',
                                                                                  unit=Unit['CELSIUS_DEGREE']))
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
CoordSysPropagated(name='_IM_COORDSYS_3_1 : Inner magnet - Polarization coordinate system',
                  visibility=Visibility['VISIBLE'],
                  transf=Transf['_IM_magnetRot'],
                  coordSys=CoordSys['_IM_COORDSYS_3'])
## _IM_MAGNET_1_2 regions
RegionFace(name='_IM_MAGNET_1_2 : _IM_MAGNET_1_2 : _IM_MAGNET_1_2', 
           magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['_U_FB6N']), 
           color=Color['SOUTH_MAGNET'], visibility=Visibility['VISIBLE'])
orientRegSurfMaterial(region=RegionFace['_IM_MAGNET_1_2'], 
                      coordSys=CoordSys['_IM_COORDSYS_3_1'], orientation='Direction', angle='270.0')
RegionFace['_IM_MAGNET_1_2'].mechanicalSet=MechanicalSet['ROTOR']
propFaces=PyOcList(session,Face)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[11.29523879516313,18.18357997095846], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
propFaces.assignRegion(region=RegionFace['_IM_MAGNET_1_2'])
magnetFaces=magnetFaces.union(propFaces)
CoordSysPropagated(name='_IM_COORDSYS_3_2 : Inner magnet - Polarization coordinate system',
                  visibility=Visibility['VISIBLE'],
                  transf=Transf['_IM_magnetRot'],
                  coordSys=CoordSys['_IM_COORDSYS_3_1'])
## _IM_MAGNET_1_3 regions
RegionFace(name='_IM_MAGNET_1_3 : _IM_MAGNET_1_3 : _IM_MAGNET_1_3', 
           magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['_U_FB6N']), 
           color=Color['NORTH_MAGNET'], visibility=Visibility['VISIBLE'])
orientRegSurfMaterial(region=RegionFace['_IM_MAGNET_1_3'], 
                      coordSys=CoordSys['_IM_COORDSYS_3_2'], orientation='Direction', angle='90.0')
RegionFace['_IM_MAGNET_1_3'].mechanicalSet=MechanicalSet['ROTOR']
propFaces=PyOcList(session,Face)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-1.5500000000000007,21.349999999999994], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
propFaces.assignRegion(region=RegionFace['_IM_MAGNET_1_3'])
magnetFaces=magnetFaces.union(propFaces)
CoordSysPropagated(name='_IM_COORDSYS_3_3 : Inner magnet - Polarization coordinate system',
                  visibility=Visibility['VISIBLE'],
                  transf=Transf['_IM_magnetRot'],
                  coordSys=CoordSys['_IM_COORDSYS_3_2'])
## _IM_MAGNET_1_4 regions
RegionFace(name='_IM_MAGNET_1_4 : _IM_MAGNET_1_4 : _IM_MAGNET_1_4', 
           magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['_U_FB6N']), 
           color=Color['SOUTH_MAGNET'], visibility=Visibility['VISIBLE'])
orientRegSurfMaterial(region=RegionFace['_IM_MAGNET_1_4'], 
                      coordSys=CoordSys['_IM_COORDSYS_3_3'], orientation='Direction', angle='270.0')
RegionFace['_IM_MAGNET_1_4'].mechanicalSet=MechanicalSet['ROTOR']
propFaces=PyOcList(session,Face)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-13.803191477725466,16.36144568885179], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
propFaces.assignRegion(region=RegionFace['_IM_MAGNET_1_4'])
magnetFaces=magnetFaces.union(propFaces)
CoordSysPropagated(name='_IM_COORDSYS_3_4 : Inner magnet - Polarization coordinate system',
                  visibility=Visibility['VISIBLE'],
                  transf=Transf['_IM_magnetRot'],
                  coordSys=CoordSys['_IM_COORDSYS_3_3'])
## _IM_MAGNET_1_5 regions
RegionFace(name='_IM_MAGNET_1_5 : _IM_MAGNET_1_5 : _IM_MAGNET_1_5', 
           magneticDC2D=MagneticDC2DFaceMagnetic(material=Material['_U_FB6N']), 
           color=Color['NORTH_MAGNET'], visibility=Visibility['VISIBLE'])
orientRegSurfMaterial(region=RegionFace['_IM_MAGNET_1_5'], 
                      coordSys=CoordSys['_IM_COORDSYS_3_4'], orientation='Direction', angle='90.0')
RegionFace['_IM_MAGNET_1_5'].mechanicalSet=MechanicalSet['ROTOR']
propFaces=PyOcList(session,Face)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-20.784032964182693,5.123375229647641], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
propFaces.assignRegion(region=RegionFace['_IM_MAGNET_1_5'])
magnetFaces=magnetFaces.union(propFaces)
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
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[10.11946691505985,20.4514848400057], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-3.83426046814,22.4936722095], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-16.32343067423045,15.944041326764248], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-22.57760517576748,3.3043285752375198], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
symFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[22.577605175767484,3.3043285752375198], coordSys=CoordSys['XY1'])
symFaces=symFaces.union(face)
regionFaces=regionFaces.union(symFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[16.323430674230455,15.944041326764248], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[3.8342604681400037,22.493672209500005], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-10.119466915059848,20.451484840005705], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-20.207901884736884,10.59752538203243], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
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
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[17.9076604289589,27.625057881588226], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
face=Face.selectByCoordinates(coordinates=[19.164550220272204,28.58134033657769], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
face=Face.selectByCoordinates(coordinates=[5.7703567139655,11.74332271944969], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
face=Face.selectByCoordinates(coordinates=[10.871081369980827,29.69942982077592], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-1.7499999999999982,32.87500000000001], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
face=Face.selectByCoordinates(coordinates=[-1.2952435228399999,34.3874300406], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
face=Face.selectByCoordinates(coordinates=[-2.2342352622000003,12.892278227399999], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
face=Face.selectByCoordinates(coordinates=[-8.6619972746,30.417204754], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-20.739219909271217,25.567809498564575], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
face=Face.selectByCoordinates(coordinates=[-21.26029826393548,27.05869025487229], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
face=Face.selectByCoordinates(coordinates=[-9.385425307068633,9.116821644903755], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
face=Face.selectByCoordinates(coordinates=[-24.886487370742582,19.516641313960967], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-31.80676271335934,8.494584786559882], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
face=Face.selectByCoordinates(coordinates=[-33.10464167916798,9.394450482838916], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
face=Face.selectByCoordinates(coordinates=[-12.951701883510468,1.8590490634250019], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
face=Face.selectByCoordinates(coordinates=[-31.605185151856503,1.1613842382292514], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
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
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[20.739219909271213,25.56780949856457], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
face=Face.selectByCoordinates(coordinates=[21.26029826393547,27.058690254872282], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
face=Face.selectByCoordinates(coordinates=[9.385425307068637,9.116821644903757], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
face=Face.selectByCoordinates(coordinates=[24.88648737074258,19.51664131396096], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[1.7499999999999982,32.875], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
face=Face.selectByCoordinates(coordinates=[1.2952435228400017,34.387430040599995], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
face=Face.selectByCoordinates(coordinates=[2.234235262200002,12.892278227400002], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
face=Face.selectByCoordinates(coordinates=[8.661997274600003,30.417204753999997], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-17.9076604289589,27.625057881588226], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
face=Face.selectByCoordinates(coordinates=[-19.1645502202722,28.58134033657769], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
face=Face.selectByCoordinates(coordinates=[-5.7703567139655,11.743322719449692], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
face=Face.selectByCoordinates(coordinates=[-10.87108136998082,29.69942982077592], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-30.72520323304702,11.823282593592916], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
face=Face.selectByCoordinates(coordinates=[-32.30413715834471,11.858150068011065], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
face=Face.selectByCoordinates(coordinates=[-11.570868552607337,6.108817073528447], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
face=Face.selectByCoordinates(coordinates=[-26.251776425694743,17.637482142507636], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
regionFaces.assignRegion(region=RegionFace['_IM_HOLE'])
INNER_MAGNET_Faces=INNER_MAGNET_Faces.union(regionFaces)
airFaces=airFaces.complement(INNER_MAGNET_Faces)
## Outer slot regions
OUTER_SLOT_Faces=PyOcList(session,Face)
## Yoke regions
RegionFace(name='_OS_YOKE : Yoke : Yoke', 
           magneticDC2D=MagneticDC2DFaceLaminatedNonConducting(sheetIronMaterial=Material['_U_M400_50A'],
                                              stackingFactor='0.97'), 
           color=Color['YOKE'], visibility=Visibility['VISIBLE'])
RegionFace['_OS_YOKE'].mechanicalSet=MechanicalSet['STATOR']
regionFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[56.212766798277215,21.024589335115753], coordSys=CoordSys['XY1'])
regionFaces=regionFaces.union(face)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[38.16938939676064,46.31421186748423], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[9.898554930792994,59.19397873187639], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-21.024589335115742,56.21276679827723], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-46.314211867484225,38.16938939676066], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-59.19397873187639,9.898554930793011], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
symFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[59.1939787318764,9.89855493079297], coordSys=CoordSys['XY1'])
symFaces=symFaces.union(face)
regionFaces=regionFaces.union(symFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[46.314211867484254,38.16938939676062], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[21.024589335115788,56.212766798277215], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-9.898554930792951,59.19397873187641], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-38.169389396760614,46.31421186748427], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-56.212766798277215,21.024589335115806], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
regionFaces.assignRegion(region=RegionFace['_OS_YOKE'])
OUTER_SLOT_Faces=OUTER_SLOT_Faces.union(regionFaces)
## Tooth regions
RegionFace(name='_OS_TOOTH : Tooth : Tooth', 
           magneticDC2D=MagneticDC2DFaceLaminatedNonConducting(sheetIronMaterial=Material['_U_M400_50A'],
                                              stackingFactor='0.97'), 
           color=Color['YOKE'], visibility=Visibility['VISIBLE'])
RegionFace['_OS_TOOTH'].mechanicalSet=MechanicalSet['STATOR']
regionFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[43.22259458220989,22.643822184505577], coordSys=CoordSys['XY1'])
regionFaces=regionFaces.union(face)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[26.109953833416622,41.22142254166441], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[2.0011720405454803,48.75377601792219], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-22.643822184505563,43.222594582209894], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-41.2214225416644,26.109953833416636], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-48.75377601792219,2.001172040545498], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
symFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[48.753776017922206,2.0011720405454594], coordSys=CoordSys['XY1'])
symFaces=symFaces.union(face)
regionFaces=regionFaces.union(symFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[41.22142254166444,26.10995383341661], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[22.643822184505602,43.222594582209894], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-2.0011720405454483,48.75377601792221], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-26.109953833416604,41.221422541664445], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-43.22259458220989,22.643822184505616], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
regionFaces.assignRegion(region=RegionFace['_OS_TOOTH'])
OUTER_SLOT_Faces=OUTER_SLOT_Faces.union(regionFaces)
## Tooth foot regions
RegionFace(name='_OS_TOOTH_FOOT : Tooth foot : Tooth foot', 
           magneticDC2D=MagneticDC2DFaceLaminatedNonConducting(sheetIronMaterial=Material['_U_M400_50A'],
                                              stackingFactor='0.97'), 
           color=Color['YOKE'], visibility=Visibility['VISIBLE'])
RegionFace['_OS_TOOTH_FOOT'].mechanicalSet=MechanicalSet['STATOR']
regionFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[34.046199676905715,17.44808593825234], coordSys=CoordSys['XY1'])
regionFaces=regionFaces.union(face)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[20.76083085339173,32.13358550839342], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[1.9126141685122988,38.208916791644064], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-17.448085938252326,34.046199676905715], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-32.13358550839341,20.760830853391738], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
propFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-38.20891679164406,1.912614168512313], coordSys=CoordSys['XY1'])
propFaces=propFaces.union(face)
regionFaces=regionFaces.union(propFaces)
symFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[38.20891679164407,1.9126141685122775], coordSys=CoordSys['XY1'])
symFaces=symFaces.union(face)
regionFaces=regionFaces.union(symFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[32.13358550839344,20.760830853391717], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[17.448085938252362,34.046199676905715], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-1.912614168512265,38.20891679164408], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-20.76083085339171,32.13358550839345], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
symPropFaces=PyOcList(session,Face)
face=Face.selectByCoordinates(coordinates=[-34.046199676905715,17.448085938252376], coordSys=CoordSys['XY1'])
symPropFaces=symPropFaces.union(face)
regionFaces=regionFaces.union(symPropFaces)
regionFaces.assignRegion(region=RegionFace['_OS_TOOTH_FOOT'])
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
## Winding regions
windingFaces=PyOcList(session,Face)
faces=PyOcList(session,Face)
faces=Face.selectByCoordinates(coordinates=[50.44586410132619,18.58214217955384], coordSys=CoordSys['XY1'])
face=Face.selectByCoordinates(coordinates=[42.09502936683361,15.017809704466151], coordSys=CoordSys['XY1'])
faces=faces.union(face)
face=Face.selectByCoordinates(coordinates=[18.58214217955387,50.445864101326194], coordSys=CoordSys['XY1'])
faces=faces.union(face)
face=Face.selectByCoordinates(coordinates=[15.017809704466176,42.095029366833614], coordSys=CoordSys['XY1'])
faces=faces.union(face)
RegionFace(name='PHASE_1_PP_1_GO : Winding phase 1 pp 1 - Positive direction', 
           magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='2*TURNS', seriesParallel=ParallelSolidConductorNumber(number=1),
                        electricComponent=CoilConductor['PHASE_1_PP_1']),
                              material=Material['_B_Copper']), 
           color=Color['PHASE_1_POS'], visibility=Visibility['VISIBLE'])
RegionFace['PHASE_1_PP_1_GO'].mechanicalSet=MechanicalSet['STATOR']
faces.assignRegion(region=RegionFace['PHASE_1_PP_1_GO'])
windingFaces=windingFaces.union(faces)
faces=PyOcList(session,Face)
faces=Face.selectByCoordinates(coordinates=[41.31553923489108,34.396328737829], coordSys=CoordSys['XY1'])
face=Face.selectByCoordinates(coordinates=[34.053319396684984,28.946459952496795], coordSys=CoordSys['XY1'])
faces=faces.union(face)
face=Face.selectByCoordinates(coordinates=[34.39632873782901,41.315539234891055], coordSys=CoordSys['XY1'])
faces=faces.union(face)
face=Face.selectByCoordinates(coordinates=[28.94645995249681,34.05331939668496], coordSys=CoordSys['XY1'])
faces=faces.union(face)
RegionFace(name='PHASE_1_PP_1_RET : Winding phase 1 pp 1 - Negative direction', 
           magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='2*TURNS', seriesParallel=ParallelSolidConductorNumber(number=1),
                              electricComponent=CoilConductor['PHASE_1_PP_1']),
                              material=Material['_B_Copper']), 
           color=Color['PHASE_1_NEG'], visibility=Visibility['VISIBLE'])
RegionFace['PHASE_1_PP_1_RET'].mechanicalSet=MechanicalSet['STATOR']
faces.assignRegion(region=RegionFace['PHASE_1_PP_1_RET'])
windingFaces=windingFaces.union(faces)
faces=PyOcList(session,Face)
faces=Face.selectByCoordinates(coordinates=[-18.582142179553834,50.445864101326194], coordSys=CoordSys['XY1'])
face=Face.selectByCoordinates(coordinates=[-15.017809704466138,42.09502936683362], coordSys=CoordSys['XY1'])
faces=faces.union(face)
face=Face.selectByCoordinates(coordinates=[-9.130324866435103,52.97847091738287], coordSys=CoordSys['XY1'])
faces=faces.union(face)
face=Face.selectByCoordinates(coordinates=[-8.041709970148622,43.964269656962976], coordSys=CoordSys['XY1'])
faces=faces.union(face)
RegionFace(name='PHASE_2_PP_1_GO : Winding phase 2 pp 1 - Positive direction', 
           magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='2*TURNS', seriesParallel=ParallelSolidConductorNumber(number=1),
                        electricComponent=CoilConductor['PHASE_2_PP_1']),
                              material=Material['_B_Copper']), 
           color=Color['PHASE_2_POS'], visibility=Visibility['VISIBLE'])
RegionFace['PHASE_2_PP_1_GO'].mechanicalSet=MechanicalSet['STATOR']
faces.assignRegion(region=RegionFace['PHASE_2_PP_1_GO'])
windingFaces=windingFaces.union(faces)
faces=PyOcList(session,Face)
faces=Face.selectByCoordinates(coordinates=[-34.396328737828995,41.31553923489109], coordSys=CoordSys['XY1'])
face=Face.selectByCoordinates(coordinates=[-28.94645995249679,34.053319396685], coordSys=CoordSys['XY1'])
faces=faces.union(face)
face=Face.selectByCoordinates(coordinates=[9.130324866435135,52.97847091738285], coordSys=CoordSys['XY1'])
faces=faces.union(face)
face=Face.selectByCoordinates(coordinates=[8.041709970148656,43.964269656962955], coordSys=CoordSys['XY1'])
faces=faces.union(face)
RegionFace(name='PHASE_2_PP_1_RET : Winding phase 2 pp 1 - Negative direction', 
           magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='2*TURNS', seriesParallel=ParallelSolidConductorNumber(number=1),
                              electricComponent=CoilConductor['PHASE_2_PP_1']),
                              material=Material['_B_Copper']), 
           color=Color['PHASE_2_NEG'], visibility=Visibility['VISIBLE'])
RegionFace['PHASE_2_PP_1_RET'].mechanicalSet=MechanicalSet['STATOR']
faces.assignRegion(region=RegionFace['PHASE_2_PP_1_RET'])
windingFaces=windingFaces.union(faces)
faces=PyOcList(session,Face)
faces=Face.selectByCoordinates(coordinates=[-41.31553923489105,34.39632873782902], coordSys=CoordSys['XY1'])
face=Face.selectByCoordinates(coordinates=[-34.053319396684955,28.94645995249682], coordSys=CoordSys['XY1'])
faces=faces.union(face)
RegionFace(name='PHASE_3_PP_1_GO : Winding phase 3 pp 1 - Positive direction', 
           magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='1*TURNS', seriesParallel=ParallelSolidConductorNumber(number=1),
                        electricComponent=CoilConductor['PHASE_3_PP_1']),
                              material=Material['_B_Copper']), 
           color=Color['PHASE_3_POS'], visibility=Visibility['VISIBLE'])
RegionFace['PHASE_3_PP_1_GO'].mechanicalSet=MechanicalSet['STATOR']
faces.assignRegion(region=RegionFace['PHASE_3_PP_1_GO'])
windingFaces=windingFaces.union(faces)
faces=PyOcList(session,Face)
faces=Face.selectByCoordinates(coordinates=[-50.445864101326194,18.58214217955388], coordSys=CoordSys['XY1'])
face=Face.selectByCoordinates(coordinates=[-42.095029366833614,15.017809704466188], coordSys=CoordSys['XY1'])
faces=faces.union(face)
face=Face.selectByCoordinates(coordinates=[-52.97847091738285,9.130324866435153], coordSys=CoordSys['XY1'])
faces=faces.union(face)
face=Face.selectByCoordinates(coordinates=[-43.964269656962955,8.04170997014867], coordSys=CoordSys['XY1'])
faces=faces.union(face)
face=Face.selectByCoordinates(coordinates=[52.978470917382865,9.130324866435117], coordSys=CoordSys['XY1'])
faces=faces.union(face)
face=Face.selectByCoordinates(coordinates=[43.96426965696296,8.041709970148634], coordSys=CoordSys['XY1'])
faces=faces.union(face)
RegionFace(name='PHASE_3_PP_1_RET : Winding phase 3 pp 1 - Negative direction', 
           magneticDC2D=MagneticDC2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='3*TURNS', seriesParallel=ParallelSolidConductorNumber(number=1),
                              electricComponent=CoilConductor['PHASE_3_PP_1']),
                              material=Material['_B_Copper']), 
           color=Color['PHASE_3_NEG'], visibility=Visibility['VISIBLE'])
RegionFace['PHASE_3_PP_1_RET'].mechanicalSet=MechanicalSet['STATOR']
faces.assignRegion(region=RegionFace['PHASE_3_PP_1_RET'])
windingFaces=windingFaces.union(faces)
airFaces=airFaces.complement(windingFaces)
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
## Mesh - Geometric parameter
ParameterGeom(name='AG_MESH_COEF : Airgap mesh coefficient', expression='1.5')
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
MeshPoint(name='INFINITEMESHPOINT : Infinite box mesh - Point discretization', lengthUnit=LengthUnit['MILLIMETER'], value='(_OS_OD+2*_L_EX)*0.1', color=Color['White'])
infinitePoints=Point.selectByRelation(formule='inv.Line.extrema',entities=infiniteLines)
if len(infinitePoints)>0 : infinitePoints.mesh=MeshPoint['INFINITEMESHPOINT']
boxLines=Line.selectByRelation(formule='Line.mesh', entities=MeshLine['INFINITE_BOX_MESH_GEN'])
for line in boxLines:
    if Point.selectByRelation(formule='inv.Line.extrema',entities=line)[0].globalCoordinates[0]<0 or Point.selectByRelation(formule='inv.Line.extrema',entities=line)[1].globalCoordinates[0]<0:
        boxLines=boxLines.complement(line)
boxLines.mesh=None
## Mesh - Airgap
AidedMesh[1].aidedMeshState=AidedMeshActivated(meshPoint=MeshPointAssigned(type=MeshPointDynamic()),
                                               meshDeviation=MeshDeviationAssignedExcludeIB(type=MeshDeviationExcludeIBRelative(value=0.1)),
                                               meshRelaxation=MeshRelaxation(lineMeshRelaxation=LineMeshRelaxationAssigned(type=LineMeshRelaxationHigh()),
                                                                             faceMeshRelaxation=FaceMeshRelaxationAssigned(type=FaceMeshRelaxationHigh())))
airgapFaces=Face.selectByRelation(formule='Face.region',entities=RegionFace['_AG_INNER','_AG_OUTER'])
airgapFaces.relaxation=RelaxFace['INACTIVFACERELAXATION']
airgapLines=Line.selectByRelation(formule='inv.Face.edge',entities=airgapFaces)
airgapLine1=Line.selectByCoordinates(coordinates=[-35.75000000000001,4.378112306951789E-15])
airgapLines=airgapLines.complement(airgapLine1)
airgapLine2=Line.selectByCoordinates(coordinates=[-36.25,4.4393446469091554E-15])
airgapLines=airgapLines.complement(airgapLine2)
airgapLines.mesh=None
airgapLines.relaxation=RelaxLine['INACTIVLINERELAXATION']
MeshPoint(name='AIRGAPMESHPOINT : Airgap mesh - Point discretization', lengthUnit=LengthUnit['MILLIMETER'], value='(_OS_ID-_IM_OD)/2*AG_MESH_COEF', color=Color['White'])
airgapPoints=Point.selectByRelation(formule='inv.Line.extrema',entities=airgapLines)
if len(airgapPoints)>0 : airgapPoints.mesh=MeshPoint['AIRGAPMESHPOINT']
MeshLineRelativeDeviation(name='MESHLINE_DEFLR : Airgap mesh - Line deflection', color=Color['White'], relativeDeviationValue=0.1)
airgapMeshPointValue=MeshPoint['AIRGAPMESHPOINT'].value
ParameterGeom(name='TMP : TMP', expression=airgapMeshPointValue)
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
    if ( res[0] < 2*float(ParameterGeom['TMP'].value)/1000 ) :
        e.mesh=MeshLine['MESHLINE_DEFLR']
ParameterGeom['TMP'].delete()
## Mesh - Stator
RelaxFaceUser(name='STATORTOOTHFACERELAXATION : Stator tooth mesh - Face relaxation', color=Color['Turquoise'], r=0.25)
RelaxLineUser(name='STATORTOOTHLINERELAXATION : Stator tooth mesh - Line relaxation', color=Color['Turquoise'], r=0.15)
toothFaces=Face.selectByRelation(formule='Face.region',entities=RegionFace['_OS_TOOTH'])
toothFaces.relaxation=RelaxFace['STATORTOOTHFACERELAXATION']
toothLines=Line.selectByRelation(formule='inv.Face.edge',entities=toothFaces)
toothLines.relaxation=RelaxLine['STATORTOOTHLINERELAXATION']
yokeLines=Line.selectByRelation(formule='inv.Face.edge Face.region',entities=RegionFace['_OS_YOKE'])
airLines=Line.selectByRelation(formule='inv.Face.edge Face.region',entities=RegionFace['AIR_STATOR'])
interfaceLines=yokeLines.intersection(airLines)
interfaceLines.mesh=None
yokeFaces=Face.selectByRelation(formule='Face.region',entities=RegionFace['_OS_YOKE'])
yokeFaces.relaxation=RelaxFace['STATORTOOTHFACERELAXATION']
yokeLine=Line.selectByCoordinates(coordinates=[62.4,0.0])
yokeLine.relaxation=RelaxLine['STATORTOOTHLINERELAXATION']
meshFaces()
generateSecondOrderElements()
## Mesh wires
with open('.\\data\\meshMetrics.properties', 'w') as meshFile:
    meshFile.write("nbNodes=" + str(len(Node[ALL])) + "\n")
    meshFile.write("nbFaces=" + str(len(FaceElement[ALL])) + "\n")
## Parameters
## Initial position parameters
VariationParameterFormula(name='ROTOR_INIT_POS : Rotor initial position', formula='27.0')
## Winding parameters
VariationParameterFormula(name='N_LAYER : Winding layer number', formula='2')
VariationParameterFormula(name='LAYER_TYPE : Winding bundle layout', formula='2')
VariationParameterFormula(name='COIL_PITCH : Winding coil pitch', formula='1')
VariationParameterFormula(name='REPRESENTED_POLE_NUMBER : Represented pole number', formula='5')
## Static parameters
VariationParameterPilot(name='CTRL_ANGLE_PILOT : Control angle', referenceValue=0.0)
VariationParameterFormula(name='CTRL_ANGLE : Control angle', formula='CTRL_ANGLE_PILOT')
VariationParameterPilot(name='IPK_PILOT : IPK', referenceValue=0.0)
VariationParameterFormula(name='IPK : IPK', formula='IPK_PILOT')
VariationParameterPilot(name='BETA_PILOT : Beta', referenceValue=0.0)
VariationParameterFormula(name='BETA : Beta', formula='BETA_PILOT')
VariationParameterFormula(name='TETA_PARK : Park Teta', formula='_IM_PN/2*(AngPos(ROTOR)-ROTOR_INIT_POS)')
VariationParameterPilot(name='K_ABC : K_ABC', referenceValue=0.0)
VariationParameterFormula(name='KDQ_ABC : K_DQ_ABC', formula='1-K_ABC')
VariationParameterPilot(name='KDQ_PSI : K_DQ_PSI', referenceValue=0.0)
VariationParameterFormula(name='KDQ_BET : K_DQ_ABC', formula='1-KDQ_PSI')
VariationParameterPilot(name='KDQ_PIL : K_DQ_PILOT', referenceValue=0.0)
VariationParameterFormula(name='KDQ_ANG : K_DQ_ANGLE', formula='1-KDQ_PIL')
VariationParameterFormula(name='K_PARK : K_PARK', formula='2/3')
VariationParameterPilot(name='ID_PILOT : ID', referenceValue=0.0)
VariationParameterFormula(name='ID : IQ', formula='KDQ_ANG*IPK*(KDQ_BET*Cosd(BETA)-KDQ_PSI*Sind(CTRL_ANGLE))+KDQ_PIL*ID_PILOT')
VariationParameterPilot(name='IQ_PILOT : IQ', referenceValue=0.0)
VariationParameterFormula(name='IQ : IQ', formula='KDQ_ANG*IPK*(KDQ_BET*Sind(BETA)+KDQ_PSI*Cosd(CTRL_ANGLE))+KDQ_PIL*IQ_PILOT')
VariationParameterFormula(name='C1 : Park Coefficient', formula='Cosd(TETA_PARK-0.0)')
VariationParameterFormula(name='S1 : Park Coefficient', formula='Sind(TETA_PARK-0.0)')
VariationParameterPilot(name='J1_PILOT : Machine Phase current', referenceValue=0.0)
VariationParameterFormula(name='J1 : Machine Phase current', formula='KDQ_ABC*(C1*ID-S1*IQ)+K_ABC*J1_PILOT')
CoilConductor['PHASE_1_PP_1'].rmsModulus='J1/1'
VariationParameterFormula(name='C2 : Park Coefficient', formula='Cosd(TETA_PARK-120.0)')
VariationParameterFormula(name='S2 : Park Coefficient', formula='Sind(TETA_PARK-120.0)')
VariationParameterPilot(name='J2_PILOT : Machine Phase current', referenceValue=0.0)
VariationParameterFormula(name='J2 : Machine Phase current', formula='KDQ_ABC*(C2*ID-S2*IQ)+K_ABC*J2_PILOT')
CoilConductor['PHASE_2_PP_1'].rmsModulus='J2/1'
VariationParameterFormula(name='C3 : Park Coefficient', formula='Cosd(TETA_PARK-240.0)')
VariationParameterFormula(name='S3 : Park Coefficient', formula='Sind(TETA_PARK-240.0)')
VariationParameterPilot(name='J3_PILOT : Machine Phase current', referenceValue=0.0)
VariationParameterFormula(name='J3 : Machine Phase current', formula='KDQ_ABC*(C3*ID-S3*IQ)+K_ABC*J3_PILOT')
CoilConductor['PHASE_3_PP_1'].rmsModulus='J3/1'
## Sensors
SensorPredefinedMagneticFlux(name='S1_1 : Magnetic flux linkage - Phase 1 pp 1 - Coil conductor', support=ComputationSupportCoilConductorMagneticFlux(coilConductor=[CoilConductor['PHASE_1_PP_1']]))
VariationParameterFormula(name='MAG_FLUX_PH1 : Magnetic flux linkage - Phase 1', formula='(S1_1)/1')
SensorPredefinedMagneticFlux(name='S2_1 : Magnetic flux linkage - Phase 2 pp 1 - Coil conductor', support=ComputationSupportCoilConductorMagneticFlux(coilConductor=[CoilConductor['PHASE_2_PP_1']]))
VariationParameterFormula(name='MAG_FLUX_PH2 : Magnetic flux linkage - Phase 2', formula='(S2_1)/1')
SensorPredefinedMagneticFlux(name='S3_1 : Magnetic flux linkage - Phase 3 pp 1 - Coil conductor', support=ComputationSupportCoilConductorMagneticFlux(coilConductor=[CoilConductor['PHASE_3_PP_1']]))
VariationParameterFormula(name='MAG_FLUX_PH3 : Magnetic flux linkage - Phase 3', formula='(S3_1)/1')
## Static parameters
VariationParameterFormula(name='PHI_D : PHI_D', formula='K_PARK*(C1*MAG_FLUX_PH1+C2*MAG_FLUX_PH2+C3*MAG_FLUX_PH3)')
VariationParameterFormula(name='PHI_Q : PHI_Q', formula='K_PARK*(-S1*MAG_FLUX_PH1-S2*MAG_FLUX_PH2-S3*MAG_FLUX_PH3)')
VariationParameterFormula(name='TORQUE_PARK : TORQUE_PARK', formula='_IM_PN/2/K_PARK*(PHI_D*IQ-PHI_Q*ID)')
VariationParameterFormula(name='TORQUE_VIRTUAL_WORKS : TORQUE_VIRTUAL_WORKS', formula='TorqueElecMag(ROTOR)')
## Region sensors
SensorOperator(name='B_IM_MAGNET_1', operator=avgOperator(), spatialFormula='ModV(B)', 
               computationSupport=surfRegSupport(computationMethod='atGaussPoints', faceRegion=[RegionFace['_IM_MAGNET_1_1'],RegionFace['_IM_MAGNET_1_2'],RegionFace['_IM_MAGNET_1_3'],RegionFace['_IM_MAGNET_1_4'],RegionFace['_IM_MAGNET_1_5']]))
SensorOperator(name='H_IM_MAGNET_1', operator=avgOperator(), spatialFormula='ModV(H)', 
               computationSupport=surfRegSupport(computationMethod='atGaussPoints', faceRegion=[RegionFace['_IM_MAGNET_1_1'],RegionFace['_IM_MAGNET_1_2'],RegionFace['_IM_MAGNET_1_3'],RegionFace['_IM_MAGNET_1_4'],RegionFace['_IM_MAGNET_1_5']]))
SensorIntegralFace(name='B_stator_tooth_int', spatialFormula='ModV(B)', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_OS_TOOTH']]))
SensorIntegralFace(name='B_stator_tooth_surf', spatialFormula='1', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_OS_TOOTH']]))
SensorOperator(name='B_stator_tooth_max', operator=maxOperator(), spatialFormula='ModV(B)', 
               computationSupport=surfRegSupport(computationMethod='atGaussPoints', faceRegion=[RegionFace['_OS_TOOTH']]))
SensorIntegralFace(name='B_stator_foot_tooth_int', spatialFormula='ModV(B)', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_OS_TOOTH_FOOT']]))
SensorIntegralFace(name='B_stator_foot_tooth_surf', spatialFormula='1', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_OS_TOOTH_FOOT']]))
SensorOperator(name='B_stator_foot_tooth_max', operator=maxOperator(), spatialFormula='ModV(B)', 
               computationSupport=surfRegSupport(computationMethod='atGaussPoints', faceRegion=[RegionFace['_OS_TOOTH_FOOT']]))
SensorIntegralFace(name='B_stator_yoke_int', spatialFormula='ModV(B)', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_OS_YOKE']]))
SensorIntegralFace(name='B_stator_yoke_surf', spatialFormula='1', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_OS_YOKE']]))
SensorOperator(name='B_stator_yoke_max', operator=maxOperator(), spatialFormula='ModV(B)', 
               computationSupport=surfRegSupport(computationMethod='atGaussPoints', faceRegion=[RegionFace['_OS_YOKE']]))
SensorIntegralFace(name='B_rotor_yoke_int', spatialFormula='ModV(B)', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_IM_YOKE']]))
SensorIntegralFace(name='B_rotor_yoke_surf', spatialFormula='1', integrationType=PlaneIntegration(),
                   support=SupportIntegralRegionFace(region=[RegionFace['_IM_YOKE']]))
SensorOperator(name='B_rotor_yoke_max', operator=maxOperator(), spatialFormula='ModV(B)', 
               computationSupport=surfRegSupport(computationMethod='atGaussPoints', faceRegion=[RegionFace['_IM_YOKE']]))
SensorPonctual(name='B_airgap', evaluationMode=None, spatialFormula='Comp(1,VLCS(_OS_POLAR,B))', coordSys=CoordSys['XY1'],
               uvw=['(_IM_OD+_OS_ID*3)/8*Cosd(360.0/_OS_SN+_VS)', '(_IM_OD+_OS_ID*3)/8*Sind(360.0/_OS_SN+_VS)'], regionFace='_AG_OUTER', mechanicalSet=MechanicalSet['STATOR'])
import math
from jarray import array
import java
def createCenterArcPathMesh(center_x, center_y,center_z,radius,step_number,min_angle,max_angle):
    nIds = []
    nCoordinates = []
    elemIds = []
    elemTypes = []
    elemParts = []
    elemNodes = []
    angle_increment = (max_angle-min_angle)/(step_number)
    nodeIdOffset = 1
    elementIdOffset= step_number+1
    for i in range(step_number+1):
        nIds.append(i+nodeIdOffset)
        angle = min_angle + i * angle_increment
        nCoordinates.append(center_x + radius*math.cos(angle))
        nCoordinates.append(center_y + radius*math.sin(angle))
        nCoordinates.append(center_z)
    for i in range(step_number):
        elemIds.append(elementIdOffset-i)
        if i<(step_number):
            elemTypes.append('Element1D2N')
            elemParts.append(1)
            elemNodes.append(nIds[len(nIds)-i-2])
            elemNodes.append(nIds[len(nIds)-i-1])
    return dict(nodeId=array(nIds,'i'),elementId=array(elemIds,'i'),nodeCoordinates=array(nCoordinates,'d'),elementType=array(elemTypes,java.lang.String),elementPart=array(elemParts,'i'),elementNodes=array(elemNodes,'i'))
ironLossAirgapMesh=createCenterArcPathMesh(0,0,0,0.03648,450,0.0,3.141592653589793)
ironLossYokeMesh=createCenterArcPathMesh(0,0,0,0.0601,450,0.0,3.141592653589793)
ImportedMeshDataSupport(name='ironLossAirgapMeshSupport',
                        mechanicalSet=MechanicalSet['STATOR'],
                        fileType=MeshFromPythonSession(nodeID=ironLossAirgapMesh["nodeId"],
                                                       nodeCoordinates=ironLossAirgapMesh["nodeCoordinates"],
                                                       elementID=ironLossAirgapMesh["elementId"],
                                                       elementType=ironLossAirgapMesh["elementType"],
                                                       elementNodes=ironLossAirgapMesh["elementNodes"],
                                                       connectivity='FLUX'))
ImportedMeshDataSupport(name='ironLossYokeMeshSupport',
                        mechanicalSet=MechanicalSet['STATOR'],
                        fileType=MeshFromPythonSession(nodeID=ironLossYokeMesh["nodeId"],
                                                       nodeCoordinates=ironLossYokeMesh["nodeCoordinates"],
                                                       elementID=ironLossYokeMesh["elementId"],
                                                       elementType=ironLossYokeMesh["elementType"],
                                                       elementNodes=ironLossYokeMesh["elementNodes"],
                                                       connectivity='FLUX'))
## Init pre_processing timer
pre_processing_timer_end=time.time()
with open(".\\data\\steps.properties", "a") as ftime:
   ftime.write("pre_processing=" + str(pre_processing_timer_end - pre_processing_timer_start) + "\n")
## Init solving timer
solving_timer_start=time.time()
## Scenario declaration
Scenario(name='SCENARIO_1', adaptive=InactivatedAdaptive())
Scenario['SCENARIO_1'].automaticCurvesCreation='no'
## collection declaration
GenericDataCollection(name='ironLossAirgapDataCollection',
                      support=DataSupport['ironLossAirgapMeshSupport'],
                      formula='B*N',
                      valuesType=NodeValues(),
                      interval=AllStepsOfAScenario(scenario=Scenario['SCENARIO_1']))
GenericDataCollection(name='ironLossYokeDataCollection',
                      support=DataSupport['ironLossYokeMeshSupport'],
                      formula='B*T',
                      valuesType=NodeValues(),
                      interval=AllStepsOfAScenario(scenario=Scenario['SCENARIO_1']))
## Solving
VariationParameter['K_ABC'].referenceValue=0.0
VariationParameter['KDQ_PIL'].referenceValue=1.0
VariationParameter['KDQ_PSI'].referenceValue=0.0
SolvingOptions['SOLVING_OPTIONS'].newtonRaphsonParameters=ParametersNewtonRaphson(precisionType=ParametersNewtonRaphsonThresholdGlobal(precision=1.0E-6,
                                                                                                                                       maximumIterationNumber=100,
                                                                                                                                       looseParams=ParametersNewtonRaphsonThresholdLoosenessDeactivated(),
                                                                                                                                       strengtheningParams=ParametersNewtonRaphsonThresholdStrengtheningDeactivated()),
                                                                                  stopSolve='stopTransientSolving',
                                                                                  relaxationFactorComputationMethod=ParametersNewtonRaphsonRelaxationFactorComputationMethodAutomatic())
Scenario['SCENARIO_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['ID_PILOT'], intervals=[IntervalStepNumber(minValue=-15.994378577370117, maxValue=0.0, stepNumber=10)]))
Scenario['SCENARIO_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['IQ_PILOT'], intervals=[IntervalStepNumber(minValue=0.0, maxValue=15.994378577370117, stepNumber=10)]))
Scenario['SCENARIO_1'].addPilot(pilot=MonoValue(parameter=VariationParameter['TEMP_MAGNET_PILOT'], value=20.0))
Scenario['SCENARIO_1'].addPilot(pilot=MonoValue(parameter=VariationParameter['ANGPOS_ROTOR'], value=27.0))
Scenario['SCENARIO_1'].solve(projectName='PROJECT_INDUCTION_MAP.FLU')
## Init solving timer
solving_timer_end=time.time()
with open(".\\data\\steps.properties", "a") as ftime:
   ftime.write("solving=" + str(solving_timer_end - solving_timer_start) + "\n")
## Init post_process timer
post_process_timer_start=time.time()
## Post processing
TXTExportTable(evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['ID_PILOT'],
                                                                                 limitMin=-15.994378577370117,
                                                                                 limitMax=0.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['IQ_PILOT'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=15.994378577370117),
                                                           SetParameterFixed(paramEvol=VariationParameter['ANGPOS_ROTOR'],
                                                                           currentValue=27.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['TEMP_MAGNET_PILOT'],
                                                                           currentValue=20.0)]),
               parameter=[VariationParameter['PHI_D']],
               filename='.\\data\\phi_d')
TXTExportTable(evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['ID_PILOT'],
                                                                                 limitMin=-15.994378577370117,
                                                                                 limitMax=0.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['IQ_PILOT'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=15.994378577370117),
                                                           SetParameterFixed(paramEvol=VariationParameter['ANGPOS_ROTOR'],
                                                                           currentValue=27.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['TEMP_MAGNET_PILOT'],
                                                                           currentValue=20.0)]),
               parameter=[VariationParameter['PHI_Q']],
               filename='.\\data\\phi_q')
TXTExportTable(evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['ID_PILOT'],
                                                                                 limitMin=-15.994378577370117,
                                                                                 limitMax=0.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['IQ_PILOT'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=15.994378577370117),
                                                           SetParameterFixed(paramEvol=VariationParameter['ANGPOS_ROTOR'],
                                                                           currentValue=27.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['TEMP_MAGNET_PILOT'],
                                                                           currentValue=20.0)]),
               parameter=[VariationParameter['TORQUE_PARK']],
               filename='.\\data\\electromag_torque')
def discretizePilot(minValue,maxValue,disc):
    values = []
    for i in range(disc):
        values.append(minValue+i*(maxValue-minValue)/(disc-1))
    return values
idValues=discretizePilot(Scenario['SCENARIO_1'].pilots[0].intervals[0].minValue,Scenario['SCENARIO_1'].pilots[0].intervals[0].maxValue,Scenario['SCENARIO_1'].pilots[0].intervals[0].stepNumber)
iqValues=discretizePilot(Scenario['SCENARIO_1'].pilots[1].intervals[0].minValue,Scenario['SCENARIO_1'].pilots[1].intervals[0].maxValue,Scenario['SCENARIO_1'].pilots[1].intervals[0].stepNumber)
pilotNames = ['ID_PILOT','IQ_PILOT']
dataAirgap = []
for i in range(len(idValues)):
    for j in range(len(iqValues)):
        values = [idValues[i],iqValues[j]]
        pos = Scenario['SCENARIO_1'].getIndexStep(parameterName=pilotNames,parameterValue=values)
        dataAirgap.append(GenericDataCollection['ironLossAirgapDataCollection'].getData(position=pos)['value'])
dataYoke = []
for i in range(len(idValues)):
    for j in range(len(iqValues)):
        values = [idValues[i],iqValues[j]]
        pos = Scenario['SCENARIO_1'].getIndexStep(parameterName=pilotNames,parameterValue=values)
        dataYoke.append(GenericDataCollection['ironLossYokeDataCollection'].getData(position=pos)['value'])
def exportData(name, data):
     with open("data/"+name+".txt", "w") as file1:
        for i in range(len(data)):
            file1.write('\t'.join("%.9g"% item for item in data[i]))
            file1.write('\n')
exportData("BN_AIRGAP",dataAirgap)
exportData("BT_YOKE",dataYoke)
## Init post_process timer
post_process_timer_end=time.time()
with open(".\\data\\steps.properties", "a") as ftime:
   ftime.write("post_process=" + str(post_process_timer_end - post_process_timer_start) + "\n")
saveProject()
closeProject()
