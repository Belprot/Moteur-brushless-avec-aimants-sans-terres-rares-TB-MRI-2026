
%
% winding_table_parameters(winding_style,Plimits,Zlimits,
%         [Kwlimit],[table_type])
% 
% =-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=
% Petri Nikkola & Christophe Besson, 2009 - 2010.
% Institut d'Energie et Systemes Electriques (IESE), 
% Haute Ecole d'Ingenierie et de Gestion du canton de Vaud (HEIG-VD),
% Yverdon-les-Bains, Switzerland.
% =-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=
%
% Calculates and shows various parameters of different pole/slot number
% configurations for three phase synchronous brushless permanent magnet
% motors in a table format. For the chosen configuration calculates also
% the optimum winding configuration which maximizes the winding factor.
% Other configurations may exist but they have a smaller winding factor.
% The winding factor is calculated using three models:
% Ragot [1], Skaar [2], and Bianchi [3].
%
% Inputs:  -----------------------------------------------------------
%  winding_style: 'All' if all teeth wound, 'Alternate' if alternate

%                 teeth wound, implies non-overlapping windings.
%                 For an overlapping winding give a number as the first
%                 argument. This number must be <= 1 and 
%                 it is the coil pitch factor: 
%                   - 1 for a full pitch coil
%                   - 5/6 for a 5/6 pitched coil etc.
%                 If not a full pitch, only the configurations which 
%                 allow the desired short pitching will be active.
%  Plimits:       A two-element vector defining the range of the 
%                 polepairs, two integers.
%  Zlimits:       A two element vector defining the range of the slot
%                 number, two integers.
%  [Kwlimit]:     [Optional] Define the limit above which Kw's are shown
%                 in the table. If given as negative does not calculate
%                 the power loss index and the program to start faster.
%                 In this case the Kw limit is taken as abs(Kwlimit).
%                 Default=0.85.
%  [table_type]:  [Optional] 'normal' or 'nonumbers'
%                 If 'nonumbers' only the color code of Kws is shown.
%                 default='normal'.
%
% For the non-overlapping winding the configurations with the number of
% slots per phase and pole, 0.25 < q < 1 can be active.
%
% The five buttons in the bottom bar have the following function, from
% left to right
% 
% [lcm(Ns,Nm)] Toggles between the factors as  
% Kw -> lcm(Ns,Nm) -> q -> Zsup -> Zli -> Zmm -> alpha_z -> Kw
% Where 
% - lcm(Ns,Nm) is the least common multiplier of the slot and pole 
%   numbers
% - q is the number of slots per pole and per phase
% - Zsup = Z-2*P is the number of magnetic segments
% - Zli=Z/Zsup is the number of tooth required to cancel the cogging 
%   torque
% - Zmm=Zli/no_phases is the number of consecutive slots per magnetic 
%   segment and phase
% - alpha_z is the electric phase angle of two consecutive teeth
%
% [Kw_n]       Plots the first harmonic amplitudes of the chosen Kw.
% 
% [bar(Kw)]    Makes the bar plot of the chosen Kw.
%
% [Wind.conf.] Shows the winding configuration. 
%
% [Legend]     Displays the legend of symbols and color codes.
%
% [Quit]       Quits the application.
%
% In the text field left to the Quit button for the chosen element are 
% shown: Z, p, Kw1, lcm(Ns,Nm), q, Zsup, Zli, and Zmm.
% 
% The cells having the combination of slot number and pole numbers
% excluded due to the design rules are marked with black.
%
% The color codes of feasible Kw's are defined as
% 
% Kw range  color
% -------------------
% > 0.95    red
% 0.90-0.95 blue
% 0.85-0.90 magenta
% -------------------
% Cells having Zli and Zmm not integer have black normal font.
% When Alternate teeth wound cells having Zmm odd are black bold.
% 
% The maximum size of the Z-p matrix is by default 3000 because too a
% large matrix may cause MATLAB to crash. The maximum matrix size,
% max_matrix_size in the beginning of the m-file can be changed.
%
% [1] P.Ragot, Modelisation analytique multiphysique pour la
%     conception optimale de moteurs synchrones a aimants permanents,
%     Ecole Polytechnique Fadarale de Lausanne (EPFL),
%     Ph.D. Thesis No 4179, 2008.
%
% [2] S.E.Skaar, O.Krovel, E.Nilssen, Distribution, coil-span and
%     winding factors for PM machines with concentrated windings, 17th
%     International Conference on Electrical Machines ICEM 2006,
%     Chania, Greece, 2006.
% 
% [3] N.Bianchi and M.Dai Pre, Use of the star of slots in designing
%     fractional-slot single-layer synchronous motors, IEE Proc.Electric.
%     Power.Appl., Vol., 153, 2006, p. 459.
%
% ----------------------------------------------------------------------
% Examples: 
% 
% Make the winding factor table with all teeth wound for polepairs 
% between 2 and 20, slot numbers between  6 and 36:
% winding_table_parameters('All',[2 20],[6 36]);
% 
% Make the winding factor table with alternate teeth wound for polepairs 
% between 2 and 30, slot numbers between 6 and 105, having active winding 
% factors when Kw>0.86, in the normal table mode
% winding_table_parameters('Alternate',[2 30],[6 105],0.86);
% 
%
% Make winding factor table with all teeth wound for polepairs between 
% 20 and 80, slot numbers between 48 and 120, the default Kw in the
% nonumbers table mode
% winding_table_parameters('All',[20 80],[48 120],[],'nonumbers');
% 
% Make winding factor table wound with overlapping full pitch coils for 
% polepairs between 1 and 10, slot numbers between 3 and 60, the default 
% Kw and table mode
% winding_table_parameters(1,[1 10],[3 60]);
%
% Make winding factor table wound with overlapping 5/6 pitch coils with
% polepairs between 1 and 10, slot numbers between 3 and 60, the default 
% Kw and table mode
% winding_table_parameters(5/6,[1 10],[3 60]);
%
% /IESE/ - |HEIG-VD| - 2010 -


function winding_table_parameters(windin,Plimits,Zlimits,...
                                    varargin);
mu0            = 4*pi*1e-7;

% BEGIN -- User defined parameters ------------------------------
% max_matrix_size: Maximum matrix size.
max_matrix_size     = 3000;
% END ----- User defined parameters ------------------------------

s_per_taup = 0;
if ischar(windin)
  winding_style = windin;
else
  winding_style = 'Overlapping';
  s_per_taup    = windin;  
end;

globvar = ['Kw_factor_',winding_style];
eval(['global ',globvar])

eval(['Kw_factor = ',globvar,';'])

no_phases    = 3;
kw_cut       = 0.85;
gui_size     = 'normal';
table_type   = 'normal';

anrg     = nargin-3;

if anrg < 0.5
  disp(sprintf('Using the default Kw_cut = %1.3f',kw_cut))
end;

if anrg == 1;
  if ~isempty(varargin{1}) && isnumeric(varargin{1}) && ...
       length(varargin{1})<1.5
    kw_cut = varargin{1};
    disp(sprintf('Using Kw_cut = %0.4f',kw_cut))
  else
    disp(sprintf('Using the default Kw_cut = %1.3f',kw_cut))
  end;   
end;

if anrg == 2;
  if ~isempty(varargin{1}) && isnumeric(varargin{1}) && ...
      length(varargin{1})<1.5
    kw_cut = varargin{1};
    disp(sprintf('Using Kw_cut = %0.4f',kw_cut))
  else
    disp(sprintf('Using the default Kw_cut = %1.3f',kw_cut))
  end;   
  if ~isempty(varargin{2}) && ischar(varargin{2})
    table_type = varargin{2};
    disp(sprintf('%s table mode',table_type))
  else
    disp(sprintf('Default %s table mode',table_type))

  end;   
end;

allteeth    = 0;
overlapping = 0;
if strcmpi(winding_style,'All') 
  allteeth=1;
  overlapping = -1;
elseif strcmpi(winding_style,'Alternate') 
  allteeth=-1;
  overlapping = -1;
elseif strcmpi(winding_style,'Overlapping') 
  allteeth=0;
  overlapping = 1;
else
  disp('Give ''All'', ''Alternate'' or ''Overlapping''')
  disp('as the first argument!');
  return;
end;

if strcmpi(table_type,'normal') 
  Kw_factor.control.table_normal=1;
elseif strcmpi(table_type,'nonumbers') 
  Kw_factor.control.table_normal=-1;
else
  disp('Give ''normal'' or ''nonumbers'' as the 6th argument');
  return;
end;

if abs(length(Plimits)-2)>1e-3
  disp('Give a two-element vector Plimits.')
  return;
end;

if abs(length(Zlimits)-2)>1e-3
  disp('Give a two-element vector Zlimits.')
  return;
end;

if Plimits(1)-Plimits(2) >= 0
  disp('The Plimits has to be a descending 2-element vector.')
  return;
end;

if Zlimits(1)-Zlimits(2) > 0
  disp('The Zlimits has to be a descending 2-element vector.')
  return;
end;

if Zlimits(1) < 3
  Zlimits(1) = 3;
end;

while mod(Zlimits(1),no_phases)
  Zlimits(1) = Zlimits(1)-1;
end;

while mod(Zlimits(2),no_phases)
  Zlimits(2) = Zlimits(2)+1;
end;

if kw_cut > 0.95
  disp('Setting kw_cut to min value 0.95')
  kw_cut = 0.95;
end;

if s_per_taup>1
  disp('Setting s/tau_p = 1.')
  s_per_taup = 1;
end;

default_font = 'Arial';

Kw_factor.machine.no_phases = no_phases;
Kw_factor.machine.ph_rad    = pi/no_phases;
Kw_factor.machine.ph_spread = 360/2/pi*Kw_factor.machine.ph_rad;
Kw_factor.machine.teeth     = winding_style;
Kw_factor.machine.spertaup  = s_per_taup;
Kw_factor.machine.allteeth  = allteeth;
Kw_factor.control.kw_cut    = kw_cut;
Kw_factor.control.gui_size  = gui_size;
Kw_factor.control.font      = default_font;

Kw_factor.control.flag_enable = 1;

[Kw_factor] = form_figures(Kw_factor,Kw_factor.machine.teeth);

Pvec  = [Plimits(1):Plimits(2)];
Nmvec = 2*Pvec;
Z1    = Zlimits(1);
Z2    = Zlimits(2);
Zvec = [Z1:no_phases:Z2];

Ncvec = Zvec;
if strcmpi(Kw_factor.machine.teeth,'Alternate')
  Zind  = find(~mod(Zvec,2));
  Zvec  = Zvec(Zind);
  Ncvec = Zvec/2;
end;

matrix_size = length(Ncvec)*length(Nmvec);
disp(sprintf('Matrix size: %i',matrix_size))

if matrix_size > max_matrix_size
  disp(sprintf('Maximum is %i',max_matrix_size))
  disp('Matrix too big!')
  disp('Decrease the polepair and/or slot number interval.')
  disp('Terminating')
  return
end;

Kw_factor.data.Nc   = Ncvec;
Kw_factor.data.Z    = Zvec;
Kw_factor.data.Nm   = Nmvec;
Kw_factor.data.Pvec = Pvec;

Kw_factor.selected.Nc     = 0;
Kw_factor.selected.Z      = 0;
Kw_factor.selected.Nm     = 0;
Kw_factor.selected.PP     = 0;
Kw_factor.selected.Kw     = 0;
Kw_factor.selected.lcm_Kw = 0;
Kw_factor.selected.q      = 0;
Kw_factor.selected.Zsup   = 0;
Kw_factor.selected.Zli    = 0;
Kw_factor.selected.Zmm    = 0;
Kw_factor.selected.Zgcd   = 0;
Kw_factor.selected.alphze = 0;

if strcmpi(Kw_factor.machine.teeth,'Overlapping')
  Kw_factor = calculate_Kws_overlapping(Kw_factor);
else
  Kw_factor = calculate_Kws(Kw_factor);
end;

if Kw_factor.control.table_normal>0;
  Kw_factor.handles = make_Kwtable(Kw_factor);
else
  Kw_factor.handles = make_Kwtable_nonumbers(Kw_factor);
end;

eval([globvar,' = Kw_factor;'])

return;
%-----------------------------------------------------
%-----------------------------------------------------
function Kw_out = calculate_Kws(Kw_calc);

Ncvec     = Kw_calc.data.Nc;
Zvec      = Kw_calc.data.Z;
Nmvec     = Kw_calc.data.Nm;
Pvec      = Kw_calc.data.Pvec;
no_phases = Kw_calc.machine.no_phases;
ph_rad    = Kw_calc.machine.ph_rad;
allteeth  = Kw_calc.machine.allteeth;

teeth      = Kw_calc.machine.teeth;
kw_cut     = Kw_calc.control.kw_cut;

Qlgth        = length(Ncvec);
Plgth        = length(Nmvec);

alphze       = zeros(Qlgth,Plgth);
Zsup         = zeros(Qlgth,Plgth);
Zli          = zeros(Qlgth,Plgth);
Zmm          = zeros(Qlgth,Plgth);
Zgcd         = zeros(Qlgth,Plgth);
Kw           = zeros(Qlgth,Plgth);
lcm_Kw       = zeros(Qlgth,Plgth);
q_fac        = zeros(Qlgth,Plgth);
ui_enable    = -1.*ones(Qlgth,Plgth);

% colormap opens a figure, so specify it to be able 
% to close immediatelly after colormap command.
hdum = figure;
clmap = colormap(cool);
close(hdum)

cc = zeros(Qlgth,Plgth);

q2   = no_phases*Nmvec;
for iQ = 1:Qlgth;
  q1   = Ncvec(iQ);
  qcm  = gcd(q1,q2);
  cc(iQ,:)     = q2./qcm;
  Zsup(iQ,:)   = Zvec(iQ)-Nmvec;
  Zli(iQ,:)    = abs(Zvec(iQ)./Zsup(iQ,:));
  Zmm(iQ,:)    = abs(Zli(iQ,:)/no_phases);
  Zgcd(iQ,:)   = gcd(Zvec(iQ),Pvec);
  alphze(iQ,:) = Pvec/Zvec(iQ)*360;
  lcm_Kw(iQ,:) = lcm(Zvec(iQ),Nmvec);
  q_fac(iQ,:)  = Zvec(iQ)./q2;
  [Kw(iQ,:),void,void] = ...
   Kw_n_all(1,Ncvec(iQ),Zvec(iQ),Nmvec,no_phases,ph_rad);
end;

ui_tag        = cell(Qlgth,Plgth);
ui_fontweight = cell(Qlgth,Plgth);
ui_bcolor     = cell(Qlgth,Plgth);
ui_fcolor     = cell(Qlgth,Plgth);
ui_nonbcolor  = cell(Qlgth,Plgth);
ui_callback   = cell(Qlgth,Plgth);
alphze_string = cell(Qlgth,Plgth);
Zsup_string   = cell(Qlgth,Plgth);
Zli_string    = cell(Qlgth,Plgth);
Zmm_string    = cell(Qlgth,Plgth);
Zgcd_string   = cell(Qlgth,Plgth);
Kw_string     = cell(Qlgth,Plgth);
LCM_string    = cell(Qlgth,Plgth);
q_facstring   = cell(Qlgth,Plgth);

for iQ = 1:Qlgth;
  for ip = 1:Plgth;
    ui_tag{iQ,ip} = ...
      sprintf('%i;%i;%i',Ncvec(iQ),Zvec(iQ),Nmvec(ip));
    ui_fontweight{iQ,ip} = 'normal';
    ui_bcolor{iQ,ip}     = 'black';
    ui_fcolor{iQ,ip}     = 'black';
    ui_nonbcolor{iQ,ip}  = 'black';
    ui_callback(iQ,ip)   = {''};
    alphze_string{iQ,ip} = '';
    Zsup_string{iQ,ip}   = '';
    Zli_string{iQ,ip}    = '';
    Zmm_string{iQ,ip}    = '';
    Zgcd_string{iQ,ip}   = '';
    Kw_string{iQ,ip}     = '';
    LCM_string{iQ,ip}    = '';
    q_facstring{iQ,ip}   = '';
  end;
end;

for iQ = 1:Qlgth;
  for ip = 1:Plgth;
    if mod(Ncvec(iQ),Nmvec(ip)) && mod(cc(iQ,ip),no_phases)
      ui_callback(iQ,ip)   = {@CB_standard};
      alphze_string{iQ,ip} = sprintf('%3.1f',alphze(iQ,ip));
      Zsup_string{iQ,ip}   = sprintf('%i',Zsup(iQ,ip));
      Zgcd_string{iQ,ip}   = sprintf('%i',Zgcd(iQ,ip));
      Zli_string{iQ,ip}    = sprintf('%2.2f',Zli(iQ,ip));
      Zmm_string{iQ,ip}    = sprintf('%2.2f',Zmm(iQ,ip));
      Kw_string{iQ,ip}     = sprintf('%1.3f',Kw(iQ,ip));
      LCM_string{iQ,ip}    = sprintf('%i',lcm_Kw(iQ,ip));
      q_facstring{iQ,ip}   = sprintf('%1.3f',q_fac(iQ,ip));
      ui_bcolor{iQ,ip}     = [0.9255 0.9137 0.8471];
      ui_fcolor{iQ,ip}     = 'black';

      if Kw(iQ,ip) >=kw_cut;
        ui_enable(iQ,ip)     = 1;
        ui_fontweight{iQ,ip} = 'bold';
        ui_nonbcolor{iQ,ip} = [0.9255 0.9137 0.8471];
      end;

      if Kw(iQ,ip) > 0.85;
        ui_enable(iQ,ip)     = 1;
        ui_fcolor{iQ,ip}     = 'magenta';
        ui_nonbcolor{iQ,ip}  = 'magenta';
        ui_fontweight{iQ,ip} = 'bold';
      end;

      if Kw(iQ,ip) > 0.9;
        ui_enable(iQ,ip)     = 1;
        ui_fcolor{iQ,ip}     = 'blue';
        ui_nonbcolor{iQ,ip}  = 'blue';
        ui_fontweight{iQ,ip} = 'bold';
      end;

      if Kw(iQ,ip) > 0.95;
        ui_enable(iQ,ip)     = 1;
        ui_fcolor{iQ,ip}     = 'red';
        ui_nonbcolor{iQ,ip}  = 'red';
        ui_fontweight{iQ,ip} = 'bold';
      end;

      if q_fac(iQ,ip)<0.25
        ui_callback(iQ,ip) = {''};
        ui_enable(iQ,ip)   = -1;
        ui_fontweight{iQ,ip} = 'normal';
        ui_nonbcolor{iQ,ip} = [0.9255 0.9137 0.8471];
      end;

      if q_fac(iQ,ip)>=1.0
        ui_callback(iQ,ip) = {''};
        ui_enable(iQ,ip)   = -1;
        ui_fontweight{iQ,ip} = 'normal';
        ui_nonbcolor{iQ,ip} = [0.9255 0.9137 0.8471];
      end;

      if mod(Zli(iQ,ip),1)>1e-9;
        ui_fontweight{iQ,ip} = 'normal';
        ui_fcolor{iQ,ip}     = 'black';
        ui_nonbcolor{iQ,ip}  = 'black';
      end;

      if mod(Zmm(iQ,ip),2)>1e-9&&allteeth<0&&abs(Zmm(iQ,ip)-1)>1e-3
        ui_fontweight{iQ,ip} = 'bold';
        ui_fcolor{iQ,ip}     = 'black';
        ui_nonbcolor{iQ,ip}  = 'black';
      end;

      if mod(Zmm(iQ,ip),1)>1e-9;
        ui_fontweight{iQ,ip} = 'normal';
        ui_fcolor{iQ,ip}     = 'black';
        ui_nonbcolor{iQ,ip}  = 'black';
      end;

      if Kw(iQ,ip)<kw_cut
        ui_callback(iQ,ip) = {''};
        ui_enable(iQ,ip)   = -1;
        ui_nonbcolor{iQ,ip} = [0.9255 0.9137 0.8471];
      end;
    end;
  end;
end;

Kw_calc.data.Kw         = Kw;
Kw_calc.data.lcm_Kw     = lcm_Kw;
Kw_calc.data.q_fac      = q_fac;
Kw_calc.data.Zsup       = Zsup;
Kw_calc.data.Zgcd       = Zgcd;
Kw_calc.data.Zli        = Zli;
Kw_calc.data.Zmm        = Zmm;
Kw_calc.data.alphze     = alphze;
Kw_calc.selected.ind(1) = 1;
Kw_calc.selected.ind(2) = 1;

Kw_calc.LCM.lcm = -1;
Kw_calc.LCM.string = {'lcm(Z,Nm)' 'q' 'Zsup' ...
                      'Zli' 'Zmm' 'alpha_z'  ...
                      'Kw1' };

Kw_calc.Kw_table.alphze_string = alphze_string;
Kw_calc.Kw_table.Zsup_string   = Zsup_string;
Kw_calc.Kw_table.Zgcd_string   = Zgcd_string;
Kw_calc.Kw_table.Zli_string    = Zli_string;
Kw_calc.Kw_table.Zmm_string    = Zmm_string;
Kw_calc.Kw_table.ui_tag        = ui_tag;
Kw_calc.Kw_table.Kw_string     = Kw_string;
Kw_calc.Kw_table.LCM_string    = LCM_string; 
Kw_calc.Kw_table.q_facstring   = q_facstring;
Kw_calc.Kw_table.ui_fcolor     = ui_fcolor;
Kw_calc.Kw_table.ui_bcolor     = ui_bcolor;
Kw_calc.Kw_table.ui_nonbcolor  = ui_nonbcolor;
Kw_calc.Kw_table.ui_ftwght     = ui_fontweight;
Kw_calc.Kw_table.ui_enable     = ui_enable;
Kw_calc.Kw_table.ui_callback   = ui_callback;

Kw_out = Kw_calc;
return;

%-----------------------------------------------------
%-----------------------------------------------------
function Kw_out = calculate_Kws_overlapping(Kw_calc);

Ncvec     = Kw_calc.data.Nc;
Zvec      = Kw_calc.data.Z;
Nmvec     = Kw_calc.data.Nm;
Pvec      = Kw_calc.data.Pvec;
no_phases = Kw_calc.machine.no_phases;
sptaup    = Kw_calc.machine.spertaup;

kw_cut    = Kw_calc.control.kw_cut;

Qlgth     = length(Ncvec);
Plgth     = length(Nmvec);

alphze    = zeros(Qlgth,Plgth);
Zsup      = zeros(Qlgth,Plgth);
Zli       = zeros(Qlgth,Plgth);
Zmm       = zeros(Qlgth,Plgth);
Kw        = zeros(Qlgth,Plgth);
lcm_Kw    = zeros(Qlgth,Plgth);
q_fac     = zeros(Qlgth,Plgth);
ui_enable = -1.*ones(Qlgth,Plgth);

for iQ = 1:Qlgth;
  Zsup(iQ,:)   = Zvec(iQ)-Nmvec;
  Zli(iQ,:)    = abs(Zvec(iQ)./Zsup(iQ,:));
  Zmm(iQ,:)    = abs(Zli(iQ,:)/no_phases);
  Zgcd(iQ,:)   = gcd(Zvec(iQ),Pvec);
  alphze(iQ,:) = Pvec/Zvec(iQ)*360;
  lcm_Kw(iQ,:) = lcm(Zvec(iQ),Nmvec);
  q_fac(iQ,:)  = Zvec(iQ)./(Nmvec.*no_phases);
  Kw(iQ,:)     = Kw_n_overlapping(1,Pvec, ...
                 Zvec(iQ),q_fac(iQ,:),sptaup,no_phases);
end;
ui_tag        = cell(Qlgth,Plgth);
ui_fontweight = cell(Qlgth,Plgth);
ui_bcolor     = cell(Qlgth,Plgth);
ui_fcolor     = cell(Qlgth,Plgth);
ui_nonbcolor  = cell(Qlgth,Plgth);
ui_callback   = cell(Qlgth,Plgth);
alphze_string = cell(Qlgth,Plgth);
Zsup_string   = cell(Qlgth,Plgth);
Zli_string    = cell(Qlgth,Plgth);
Zmm_string    = cell(Qlgth,Plgth);
Zgcd_string   = cell(Qlgth,Plgth);
Kw_string     = cell(Qlgth,Plgth);
LCM_string    = cell(Qlgth,Plgth);
q_facstring   = cell(Qlgth,Plgth);

for iQ = 1:Qlgth;
  for ip = 1:Plgth;
    ui_tag{iQ,ip} = ...
      sprintf('%i;%i;%i',Ncvec(iQ),Zvec(iQ),Nmvec(ip));
    ui_fontweight{iQ,ip} = 'normal';
    ui_bcolor{iQ,ip}     = 'black';
    ui_fcolor{iQ,ip}     = 'black';
    ui_nonbcolor{iQ,ip}  = 'black';
    ui_callback(iQ,ip)   = {''};
    alphze_string{iQ,ip} = '';
    Zsup_string{iQ,ip}   = '';
    Zli_string{iQ,ip}    = '';
    Zmm_string{iQ,ip}    = '';
    Zgcd_string{iQ,ip}   = '';
    Kw_string{iQ,ip}     = '';
    LCM_string{iQ,ip}    = '';
    q_facstring{iQ,ip}   = '';
  end;
end;

for iQ = 1:Qlgth;
  for ip = 1:Plgth;
     if mod(q_fac(iQ,ip),1)<1e-6
      ui_callback(iQ,ip)   = {@CB_standard};
      alphze_string{iQ,ip} = sprintf('%3.1f',alphze(iQ,ip));
      Zsup_string{iQ,ip}   = sprintf('%i',Zsup(iQ,ip));
      Zgcd_string{iQ,ip}   = sprintf('%i',Zgcd(iQ,ip));
      Zli_string{iQ,ip}    = sprintf('%2.2f',Zli(iQ,ip));
      Zmm_string{iQ,ip}    = sprintf('%2.2f',Zmm(iQ,ip));
      Kw_string{iQ,ip}     = sprintf('%1.3f',Kw(iQ,ip));
      LCM_string{iQ,ip}    = sprintf('%i',lcm_Kw(iQ,ip));
      q_facstring{iQ,ip}   = sprintf('%2.3f',q_fac(iQ,ip));
      ui_bcolor{iQ,ip}     = [0.9255 0.9137 0.8471];
      ui_fcolor{iQ,ip}     = 'black';

      if Kw(iQ,ip) >=kw_cut;
        ui_enable(iQ,ip)     = 1;
        ui_fontweight{iQ,ip} = 'bold';
        ui_nonbcolor{iQ,ip} = [0.9255 0.9137 0.8471];
      end;

      if Kw(iQ,ip) > 0.85;
        ui_enable(iQ,ip)     = 1;
        ui_fcolor{iQ,ip}     = 'magenta';
        ui_nonbcolor{iQ,ip}  = 'magenta';
        ui_fontweight{iQ,ip} = 'bold';
      end;

      if Kw(iQ,ip) > 0.9;
        ui_enable(iQ,ip)     = 1;
        ui_fcolor{iQ,ip}     = 'blue';
        ui_nonbcolor{iQ,ip}  = 'blue';
        ui_fontweight{iQ,ip} = 'bold';
      end;

      if Kw(iQ,ip) > 0.95;
        ui_enable(iQ,ip)     = 1;
        ui_fcolor{iQ,ip}     = 'red';
        ui_nonbcolor{iQ,ip}  = 'red';
        ui_fontweight{iQ,ip} = 'bold';
      end;

      if Kw(iQ,ip)<kw_cut
        ui_callback(iQ,ip) = {''};
        ui_enable(iQ,ip)   = -1;
        ui_nonbcolor{iQ,ip} = [0.9255 0.9137 0.8471];
      end;

      acomp = Zvec(iQ)/2/Pvec(ip)*sptaup;
      if abs(round(acomp)-acomp) > 5e-2;
        ui_callback(iQ,ip) = {''};
        ui_enable(iQ,ip)   = -1;
        ui_nonbcolor{iQ,ip} = [0.9255 0.9137 0.8471];
      end;

      end;
  end;
end;

Kw_calc.data.Kw         = Kw;
Kw_calc.data.lcm_Kw     = lcm_Kw;
Kw_calc.data.q_fac      = q_fac;
Kw_calc.data.Zsup       = Zsup;
Kw_calc.data.Zgcd       = Zgcd;
Kw_calc.data.Zli        = Zli;
Kw_calc.data.Zmm        = Zmm;
Kw_calc.data.alphze     = alphze;
Kw_calc.selected.ind(1) = 1;
Kw_calc.selected.ind(2) = 1;

Kw_calc.LCM.lcm = -1;
Kw_calc.LCM.string = {'lcm(Z,Nm)' 'q' 'Zsup' ...
                      'Zli' 'Zmm' 'alpha_z'  ...
                      'Kw1' };

Kw_calc.Kw_table.alphze_string = alphze_string;
Kw_calc.Kw_table.Zsup_string   = Zsup_string;
Kw_calc.Kw_table.Zgcd_string   = Zgcd_string;
Kw_calc.Kw_table.Zli_string    = Zli_string;
Kw_calc.Kw_table.Zmm_string    = Zmm_string;
Kw_calc.Kw_table.ui_tag        = ui_tag;
Kw_calc.Kw_table.Kw_string     = Kw_string;
Kw_calc.Kw_table.LCM_string    = LCM_string; 
Kw_calc.Kw_table.q_facstring   = q_facstring;
Kw_calc.Kw_table.ui_fcolor     = ui_fcolor;
Kw_calc.Kw_table.ui_bcolor     = ui_bcolor;
Kw_calc.Kw_table.ui_nonbcolor  = ui_nonbcolor;
Kw_calc.Kw_table.ui_ftwght     = ui_fontweight;
Kw_calc.Kw_table.ui_enable     = ui_enable;
Kw_calc.Kw_table.ui_callback   = ui_callback;

Kw_out = Kw_calc;
return;

%-----------------------------------------------------
%-----------------------------------------------------
function Kw_out = make_Kwtable(Kw_mke);

Ncvec = Kw_mke.data.Nc;
Nmvec = Kw_mke.data.Nm;
Zvec  = Kw_mke.data.Z;
Pvec  = Kw_mke.data.Pvec;
Qlgth = length(Ncvec);

left_margin = 5;
btm_margin  = 50;
v_gap       = 2;
h_gap       = 2;
btn_hgap    = 5;
label_width = 30;
btn_width   = 60;
width       = 35;
height      = 16;
l_height    = 12;
ui_style    = 'Pushbutton';

ver_pos(1) = btm_margin;
for iQ = 2:Qlgth;
  ver_pos(iQ) = ver_pos(iQ-1)+height+v_gap; 
end;

hor_pos(1) = label_width+left_margin;
for ip = 2:length(Nmvec);
  hor_pos(ip) = hor_pos(ip-1)+width+h_gap;
end;

text_width   = 280;
logo1_width  = 75;
logo1_height = 3/8*logo1_width;
logo2_width  = 75;
logo2_height = logo1_height;

min_width = 4*btn_width+text_width+2*btn_hgap+3*h_gap + ...
            5*h_gap+logo1_width+logo2_width;
figure_width = max([hor_pos(end)+width+h_gap+h_gap+label_width,min_width]);

figure_geom = [5 100  figure_width ...
               ver_pos(end)+height+v_gap+2*(l_height+v_gap)];

btn_height  = btm_margin/2-4*v_gap;
text_height = btn_height;
btn_verp(4:6)= 2*v_gap;
btn_verp(1:3)= btn_verp(4)+btn_height+v_gap;
btn_verp(7) = btn_verp(1);
btn_verp(8) = 2*v_gap;
btn_horp(1) = h_gap;
btn_horp(2) = btn_horp(1)+btn_width+btn_hgap;
btn_horp(3) = btn_horp(2)+btn_width+btn_hgap;
btn_horp(4) = btn_horp(1);
btn_horp(5) = btn_horp(2);
btn_horp(6) = btn_horp(3);
text_field_pos{1} = ...
  [btn_horp(6)+btn_width+1*h_gap btn_verp(4) text_width text_height];
text_field_pos{2} = ...
  [btn_horp(3)+btn_width+1*h_gap btn_verp(1) text_width text_height];
btn_horp(7) = figure_geom(3)-btn_width-h_gap;
btn_horp(8) = figure_geom(3)-btn_width-h_gap;
no_btn      = length(btn_horp);
no_txt      = length(text_field_pos);
btn_string  = {Kw_mke.LCM.string{1},'Kw_n','bar(Kw)','MMF', ...
               'Wind.conf.' 'Legend','Start Gui','Quit'};
btn_callback = {{@CB_change_lcm}   ...
                {@CB_plot_Kwn}     ...
                {@CB_bar_Kwn}      ...
                {' '}              ...
                {@CB_winding_conf} ...
                {@CB_legend}       ...
                {' '}              ...
                {@CB_Quitall}};
ind_btngui = find(strcmpi(btn_string,'Start Gui'));
ind_btnmmf = find(strcmpi(btn_string,'MMF'));

logo1_horp = text_field_pos{1}(1)+text_width+h_gap;
logo1_verp = (min(ver_pos)-logo1_height)/2;
logo2_horp = logo1_horp+logo1_width+2*h_gap;
logo2_verp = (min(ver_pos)-logo2_height)/2;

tits_th  = ' teeth wound.';
tit_th   = ' / P.Nikkola / 2010 / IESE / HEIG-VD / ';
fig_name{1} = sprintf('Winding factor table. %s %s %s',...
  Kw_mke.machine.teeth,tits_th,tit_th);

if strcmpi(Kw_mke.machine.teeth,'Overlapping')
  tits_th = sprintf('windings. s/taup=%1.3f. ',...
           Kw_mke.machine.spertaup);
  fig_name{1} = sprintf('Winding factor Kw. %s %s %s',...
    Kw_mke.machine.teeth,tits_th,tit_th);
end;

fig_name{2} = sprintf('lcm(Z,Nc) table. %s %s %s',...
  Kw_mke.machine.teeth,tits_th,tit_th);
fig_name{3} = sprintf('q factor table. %s %s %s',...
  Kw_mke.machine.teeth,tits_th,tit_th);
fig_name{4} = sprintf('Zsup table. %s %s %s',...
  Kw_mke.machine.teeth,tits_th,tit_th);
fig_name{5} = sprintf('Zli table. %s %s %s',...
  Kw_mke.machine.teeth,tits_th,tit_th);
fig_name{6} = sprintf('Zmm table. %s %s %s',...
  Kw_mke.machine.teeth,tits_th,tit_th);
fig_name{7} = sprintf('alpha_z table. %s %s %s',...
  Kw_mke.machine.teeth,tits_th,tit_th);
figure(Kw_mke.figures.main_figure);
set(Kw_mke.figures.main_figure,'visible','off');
set(Kw_mke.figures.main_figure,'Name',fig_name{1},'NumberTitle','off', ...
  'ToolBar','none')
set(Kw_mke.figures.main_figure,'Color',[0.92549 0.913725 0.847059])
set(Kw_mke.figures.main_figure,'position',figure_geom)
clf

for iqq = 1:Qlgth;
  iQ = Qlgth-iqq+1;  
  for ip = 1:length(Nmvec);
    ui_handle(iQ,ip)=uicontrol('Style',ui_style,                ...
      'String',Kw_mke.Kw_table.Kw_string{iQ,ip},                ...
      'Position',[hor_pos(ip),ver_pos(iqq),width,height],       ...
      'Callback',                                               ...
      [Kw_mke.Kw_table.ui_callback(iQ,ip) Kw_mke.machine.teeth],...
      'Tag',Kw_mke.Kw_table.ui_tag{iQ,ip},                      ...
      'Fontweight',Kw_mke.Kw_table.ui_ftwght{iQ,ip},            ...
      'FontName',Kw_mke.control.font,                           ...
      'ForegroundColor',Kw_mke.Kw_table.ui_fcolor{iQ,ip},       ...
      'BackgroundColor',Kw_mke.Kw_table.ui_bcolor{iQ,ip});
      if Kw_mke.Kw_table.ui_enable(iQ,ip) < 0;
        set(ui_handle(iQ,ip),'Enable','Off');
      end;
  end;
end;

for iqq=1:Qlgth;
  iQ = Qlgth-iqq+1;  
   ui_NLhandle(iQ) = uicontrol('Style','Text','String',...
    num2str(Zvec(iqq)),'Position',                     ...
    [h_gap,ver_pos(iQ),label_width,height],            ...
    'FontName',Kw_mke.control.font);
end;                  

for iqq=1:Qlgth;
  iQ = Qlgth-iqq+1;  
   ui_NRhandle(iQ) = uicontrol('Style','Text','String',        ...
    num2str(Zvec(iqq)),'Position',                             ...
    [hor_pos(end)+width+h_gap,ver_pos(iQ),label_width,height], ...
    'FontName',Kw_mke.control.font);
end;                  

for ip=1:length(Pvec);
  ui_Phandle(ip) = uicontrol('Style','Text','String',       ...
    num2str(Pvec(ip)),'Position',                           ...
    [hor_pos(ip),ver_pos(end)+height+v_gap,width,l_height], ...
    'FontName',Kw_mke.control.font);
end;                  

for ip=1:length(Pvec);
  ui_Nmhandle(ip) = uicontrol('Style','Text','String',                ...
    num2str(Nmvec(ip)),'Position',                                    ...
    [hor_pos(ip),ver_pos(end)+height+l_height+2*v_gap,width,l_height],...
    'FontName',Kw_mke.control.font);
end;                  

i_L1handle = uicontrol('Style','Text','String','Z \ p',              ...
  'Position',[h_gap,ver_pos(end)+height+v_gap,label_width,l_height], ...
    'FontName',Kw_mke.control.font);

ui_L2handle = uicontrol('Style','Text','String','Nm',     ...
  'Position',[h_gap,ver_pos(end)+height+l_height+2*v_gap, ...
  label_width,l_height],'FontName',Kw_mke.control.font);

ui_R1handle = uicontrol('Style','Text','String','p / Z', ...
  'Position',[hor_pos(end)+width+h_gap,                  ...
   ver_pos(end)+height+v_gap,label_width,l_height],      ...
  'FontName',Kw_mke.control.font);

ui_R2handle = uicontrol('Style','Text','String','Nm',         ...
  'Position',[hor_pos(end)+width+h_gap,                       ...
  ver_pos(end)+height+l_height+2*v_gap,label_width,l_height], ...
  'FontName',Kw_mke.control.font);

for ib=1:no_btn;
  ui_btnhandle(ib) = uicontrol('Style','Pushbutton',     ...
    'String',btn_string{ib},'Position',                  ...
    [btn_horp(ib) btn_verp(ib) btn_width btn_height],    ...
    'Callback',[btn_callback{ib}, Kw_mke.machine.teeth], ...
    'FontName',Kw_mke.control.font);
end;
set(ui_btnhandle(ind_btngui),'enable','off','string','','style','text')
set(ui_btnhandle(ind_btnmmf),'enable','off','string','','style','text')

hlg1 = subplot('position',[0.1*ones(4,1)]);
set(hlg1,'units','pixels')
set(hlg1,'position',[logo1_horp logo1_verp logo1_width logo1_height]);
if exist('logo_iese_bmp.bmp')
  ieselogo = imread('logo_iese_bmp.bmp');
  iese_logo = image(ieselogo,'parent',hlg1);
else
  text(0,0.4,'/IESE/');
end;
set(hlg1,'visible','off')

hlg2 = subplot('position',[0.1*ones(4,1)]);
set(hlg2,'units','pixels')
set(hlg2,'position',[logo2_horp logo2_verp logo2_width logo2_height]);
if exist('HEIG-VD_small.bmp')
  heiglogo = imread('HEIG-VD_small.bmp');
  heig_logo = image(heiglogo,'parent',hlg2);
else
  text(0,0.4,' |HEIG-VD|');
end;
set(hlg2,'visible','off')

text_string{2} = sprintf(...
     'Z=%i   P=%i   Kw1=%1.3f   lcm(Z,Nm)=%i   q=%1.3f',...
                       Kw_mke.selected.Z,       ...
                       Kw_mke.selected.PP,      ...
                       Kw_mke.selected.Kw,      ...
                       Kw_mke.selected.lcm_Kw,  ...
                       Kw_mke.selected.q);

text_string{1} = sprintf(...
 'Zsup=%i   Zli=%2.2f   Zmm = %2.2f   alpha_z = %3.1f deg',...
                       Kw_mke.selected.Zsup,    ...
                       Kw_mke.selected.Zli,     ...
                       Kw_mke.selected.Zmm,     ...
                       Kw_mke.selected.alphze);

for itx = 1:length(text_string)
  ui_texthandle(itx) = uicontrol('Style','Text','String', ...
   text_string{itx},'Position',text_field_pos{itx},       ...
   'FontName',Kw_mke.control.font);
end;
set(Kw_mke.figures.main_figure,'visible','on');

Kw_out.figure_name   = fig_name;
Kw_out.ui_handle     = ui_handle;
Kw_out.ui_NLhandle   = ui_NLhandle;
Kw_out.ui_NRhandle   = ui_NRhandle;
Kw_out.ui_Phandle    = ui_Phandle;
Kw_out.ui_Nmhandle   = ui_Nmhandle;
Kw_out.i_L1handle    = i_L1handle;
Kw_out.ui_L2handle   = ui_L2handle;
Kw_out.ui_R1handle   = ui_R1handle;
Kw_out.ui_R2handle   = ui_R2handle;
Kw_out.ui_btnhandle  = ui_btnhandle;
Kw_out.ui_texthandle = ui_texthandle;

return;

%-----------------------------------------------------
%-----------------------------------------------------
function Kw_out = make_Kwtable_nonumbers(Kw_mke);

Ncvec = Kw_mke.data.Nc;
Nmvec = Kw_mke.data.Nm;
Zvec  = Kw_mke.data.Z;
Pvec  = Kw_mke.data.Pvec;
Qlgth = length(Ncvec);

left_margin = 5;
btm_margin  = 35;
v_gap       = 1;
h_gap       = 1;
btn_hgap    = 5;
label_width = 15;
btn_width   = 60;
width       = 10;
height      = 10;
l_height    = 25;
ui_style    = 'Pushbutton';

ver_pos(1) = btm_margin;
for iQ = 2:Qlgth;
  ver_pos(iQ) = ver_pos(iQ-1)+height+v_gap; 
end;

hor_pos(1) = label_width+left_margin;
for ip = 2:length(Nmvec);
  hor_pos(ip) = hor_pos(ip-1)+width+h_gap;
end;

text_width  = 280;
logo1_width  = 75;
logo1_height = 3/8*logo1_width;
logo2_width  = 75;
logo2_height = logo1_height;

min_width = 4*btn_width+text_width+2*btn_hgap+4*h_gap + ...
            5*h_gap+logo1_width+logo2_width;
figure_width = max([hor_pos(end)+2*label_width+width+h_gap+h_gap,min_width]);

figure_geom = [5 100  figure_width ...
               ver_pos(end)+height+v_gap+(l_height+v_gap)];

btn_height  = btm_margin/2-4*v_gap;
text_height = btn_height;
btn_verp(4:6)= 2*v_gap;
btn_verp(1:3)= btn_verp(4)+btn_height+v_gap;
btn_verp(7) = btn_verp(1);
btn_verp(8) = 2*v_gap;
btn_horp(1) = h_gap;
btn_horp(2) = btn_horp(1)+btn_width+btn_hgap;
btn_horp(3) = btn_horp(2)+btn_width+btn_hgap;
tn_horp(4) = btn_horp(1);
btn_horp(5) = btn_horp(2);
btn_horp(6) = btn_horp(3);
text_field_pos{1} = ...
  [btn_horp(6)+btn_width+1*h_gap btn_verp(4) text_width text_height];
text_field_pos{2} = ...
  [btn_horp(3)+btn_width+1*h_gap btn_verp(1) text_width text_height];
btn_horp(7) = figure_geom(3)-btn_width-h_gap;
btn_horp(8) = figure_geom(3)-btn_width-h_gap;
no_btn      = length(btn_horp);
no_txt      = length(text_field_pos);
btn_string  = {Kw_mke.LCM.string{7},'Kw_n','bar(Kw)','MMF', ...
               'Wind.conf.' 'Legend','Start Gui','Quit'};
btn_callback = {{' '}                 ...
                {@CB_plot_Kwn}        ...
                {@CB_bar_Kwn}         ...
                {' '}                 ...
                {@CB_winding_conf}    ...
                {@CB_legend}          ...
                {@CB_Start_Brushless_gui}  ...
                {@CB_Quitall}};
ind_btngui = find(strcmpi(btn_string,'Start Gui'));
ind_btnmmf = find(strcmpi(btn_string,'MMF'));
ind_btnkw1 = find(strcmpi(btn_string,'Kw1'));

logo1_horp = text_field_pos{1}(1)+text_width+h_gap;
logo1_verp = (min(ver_pos)-logo1_height)/2;
logo2_horp = logo1_horp+logo1_width+2*h_gap;
logo2_verp = (min(ver_pos)-logo2_height)/2;

tits_th = 'teeth wound';
tit_th  = '/ P.Nikkola / 2010 / IESE / HEIG-VD / ';
fig_name{1} = sprintf('Winding factor table. %s %s',...
  Kw_mke.machine.teeth,tit_th);

if strcmpi(Kw_mke.machine.teeth,'Overlapping')
  tits_th = sprintf('windings. s/taup=%1.3f',...
           Kw_mke.machine.spertaup);
  fig_name{1} = sprintf('Winding factor Kw. %s %s %s',...
    Kw_mke.machine.teeth,tits_th,tit_th);
end;

fig_name{1} = sprintf('Winding factor table. %s %s %s',...
  Kw_mke.machine.teeth,tits_th,tit_th);

figure(Kw_mke.figures.main_figure);
set(Kw_mke.figures.main_figure,'visible','off');
set(Kw_mke.figures.main_figure,'Name',fig_name{1},'NumberTitle','off', ...
  'ToolBar','none')
set(Kw_mke.figures.main_figure,'Color',[0.92549 0.913725 0.847059])
set(Kw_mke.figures.main_figure,'position',figure_geom)
clf

for iqq = 1:Qlgth;
  iQ = Qlgth-iqq+1;  
  for ip = 1:length(Nmvec);
    ui_handle(iQ,ip)=uicontrol('Style',ui_style,                ...
      'Position',[hor_pos(ip),ver_pos(iqq),width,height],       ...
      'Callback',                                               ...
      [Kw_mke.Kw_table.ui_callback(iQ,ip),Kw_mke.machine.teeth],...
      'Tag',Kw_mke.Kw_table.ui_tag{iQ,ip},                      ...
      'Fontweight',Kw_mke.Kw_table.ui_ftwght{iQ,ip},            ...
      'backgroundColor',Kw_mke.Kw_table.ui_nonbcolor{iQ,ip});
      if Kw_mke.Kw_table.ui_enable(iQ,ip) < 0;
        set(ui_handle(iQ,ip),'Style','text');
      end;
  end;
end;

i_Lhandle = uicontrol('Style','Text','String','Z',...
  'Position',[h_gap,ver_pos(ceil(length(ver_pos)/2)),label_width,l_height]);
i_Thandle = uicontrol('Style','Text','String','PP',...
  'Position',[hor_pos(floor(length(hor_pos)/2)),...
  ver_pos(end)+height+v_gap,label_width,l_height]);

for iqq=1:Qlgth;
  iQ = Qlgth-iqq+1;  
   ui_NLhandle(iQ) = uicontrol('Style','Text','String',...
    num2str(Zvec(iqq)),'Position',...
    [h_gap,ver_pos(iQ),label_width,height]);
  set(ui_NLhandle(iQ),'FontSize',7)
end;                  

for iqq=1:Qlgth;
  iQ = Qlgth-iqq+1;  
   ui_NRhandle(iQ) = uicontrol('Style','Text','String',...
    num2str(Zvec(iqq)),'Position',...
    [hor_pos(end)+width+h_gap,ver_pos(iQ),label_width,height]);
  set(ui_NRhandle(iQ),'FontSize',7)
end;                  

for ip=1:length(Pvec);
  ui_Phandle(ip) = uicontrol('Style','Text','Position',...
    [hor_pos(ip),ver_pos(end)+height+v_gap,width,l_height]);
    [outstrn,posit] = textwrap(ui_Phandle(ip),{num2str(Pvec(ip))});
    set(ui_Phandle(ip),'String',num2cell(num2str(Pvec(ip))),...
     'FontSize',5);
end;                  

i_L1handle = uicontrol('Style','Text','String','   p Z',...
  'Position',[h_gap,ver_pos(end)+height+v_gap,label_width,l_height],...
   'FontSize',7);

ui_R1handle = uicontrol('Style','Text','String','p  Z',...
  'Position',[hor_pos(end)+width+h_gap,...
   ver_pos(end)+height+v_gap,label_width,l_height],'FontSize',7);

for ib=1:no_btn;
  ui_btnhandle(ib) = uicontrol('Style','Pushbutton',     ...
    'String',btn_string{ib},'Position',                  ...
    [btn_horp(ib) btn_verp(ib) btn_width btn_height],    ...
    'Callback',[btn_callback{ib}, Kw_mke.machine.teeth], ...
    'FontName',Kw_mke.control.font);
end;                  

set(ui_btnhandle(ind_btngui),'enable','off','string','','style','text')
set(ui_btnhandle(ind_btnmmf),'enable','off','string','','style','text')
set(ui_btnhandle(ind_btnkw1),'enable','off','string','','style','text')

hlg1 = subplot('position',[0.1*ones(4,1)]);
set(hlg1,'units','pixels')
set(hlg1,'position',[logo1_horp logo1_verp logo1_width logo1_height]);
if exist('logo_iese_bmp.bmp')
  ieselogo = imread('logo_iese_bmp.bmp');
  iese_logo = image(ieselogo,'parent',hlg1);
else
  text(0,0.4,'/IESE/');
end;
set(hlg1,'visible','off')

hlg2 = subplot('position',[0.1*ones(4,1)]);
set(hlg2,'units','pixels')
set(hlg2,'position',[logo2_horp logo2_verp logo2_width logo2_height]);
if exist('HEIG-VD_small.bmp')
  heiglogo = imread('HEIG-VD_small.bmp');
  heig_logo = image(heiglogo,'parent',hlg2);
else
  text(0,0.4,' |HEIG-VD|');
end;
set(hlg2,'visible','off')

text_string{2} = sprintf(...
     'Z=%i   P=%i   Kw1=%1.3f   lcm(Z,Nm)=%i   q=%1.3f',...
                       Kw_mke.selected.Z,       ...
                       Kw_mke.selected.PP,      ...
                       Kw_mke.selected.Kw,      ...
                       Kw_mke.selected.lcm_Kw,  ...
                       Kw_mke.selected.q);

text_string{1} = sprintf(...
 'Zsup=%i   Zli=%2.2f   Zmm = %2.2f   alpha_z = %3.1f deg',...
                       Kw_mke.selected.Zsup,    ...
                       Kw_mke.selected.Zli,     ...
                       Kw_mke.selected.Zmm,     ...
                       Kw_mke.selected.alphze);

for itx = 1:length(text_string)
  ui_texthandle(itx) = uicontrol('Style','Text','String', ...
   text_string{itx},'Position',text_field_pos{itx},       ...
   'FontName',Kw_mke.control.font);
end;
set(Kw_mke.figures.main_figure,'visible','on');

Kw_out.figure_name   = fig_name;
Kw_out.ui_handle     = ui_handle;
Kw_out.ui_NLhandle   = ui_NLhandle;
Kw_out.ui_NRhandle   = ui_NRhandle;
Kw_out.ui_Phandle    = ui_Phandle;
Kw_out.ui_btnhandle  = ui_btnhandle;
Kw_out.ui_texthandle = ui_texthandle;
Kw_out.ui_btnhandle  = ui_btnhandle;
Kw_out.i_Lhandle     = i_Lhandle;
return;

% ==== START OF CALLBACKS =========================================
% =================================================================

function CB_standard(varargin)

globvar = ['Kw_factor_',varargin{3}];
eval(['global ',globvar])
eval(['Kw_factor = ',globvar,';'])

hl = varargin{1};
Ns_P_str = get(hl,'Tag');
ind_cl = findstr(Ns_P_str,';');
Nc     = str2num(Ns_P_str(1:ind_cl(1)-1));
Z      = str2num(Ns_P_str(ind_cl(1)+1:ind_cl(2)-1));
Nm     = str2num(Ns_P_str(ind_cl(2)+1:end));
ppair  = Nm/2;

ind_N  = find(Kw_factor.data.Z==Z);
ind_P  = find(Kw_factor.data.Pvec==ppair);
Kw     = Kw_factor.data.Kw(ind_N,ind_P);
lcm_Kw = Kw_factor.data.lcm_Kw(ind_N,ind_P);
q      = Kw_factor.data.q_fac(ind_N,ind_P);
Zsup   = Kw_factor.data.Zsup(ind_N,ind_P);
Zgcd   = Kw_factor.data.Zgcd(ind_N,ind_P);
Zli    = Kw_factor.data.Zli(ind_N,ind_P);
Zmm    = Kw_factor.data.Zmm(ind_N,ind_P);
alphze = Kw_factor.data.alphze(ind_N,ind_P);

if Kw_factor.control.table_normal > 0 
  set(Kw_factor.handles.ui_handle(Kw_factor.selected.ind(1),...
    Kw_factor.selected.ind(2)),...
    'foregroundcolor',...
    Kw_factor.Kw_table.ui_fcolor{Kw_factor.selected.ind(1),...
    Kw_factor.selected.ind(2)},...
    'backgroundcolor',...
    Kw_factor.Kw_table.ui_bcolor{Kw_factor.selected.ind(1),...
    Kw_factor.selected.ind(2)});
else
  set(Kw_factor.handles.ui_handle(Kw_factor.selected.ind(1),...
    Kw_factor.selected.ind(2)),...
    'backgroundcolor',...
    Kw_factor.Kw_table.ui_nonbcolor{Kw_factor.selected.ind(1),...
    Kw_factor.selected.ind(2)});
end;

set(Kw_factor.handles.ui_handle(ind_N,ind_P),'backgroundcolor','green')
Kw_factor.selected.ind(1) = ind_N;
Kw_factor.selected.ind(2) = ind_P;

Kw_factor.selected.Nc      = Nc;
Kw_factor.selected.Z       = Z;
Kw_factor.selected.PP      = ppair;
Kw_factor.selected.Nm      = 2*ppair;
Kw_factor.selected.Kw      = Kw;
Kw_factor.selected.lcm_Kw  = lcm_Kw;
Kw_factor.selected.q       = q;
Kw_factor.selected.Zsup    = Zsup;
Kw_factor.selected.Zgcd    = Zgcd;
Kw_factor.selected.Zli     = Zli;
Kw_factor.selected.Zmm     = Zmm;
Kw_factor.selected.alphze  = alphze;

text_string{2} = sprintf(...
     'Z=%i   P=%i   Kw1=%1.3f   lcm(Z,Nm)=%i   q=%1.3f',...
                       Kw_factor.selected.Z,       ...
                       Kw_factor.selected.PP,      ...
                       Kw_factor.selected.Kw,      ...
                       Kw_factor.selected.lcm_Kw,  ...
                       Kw_factor.selected.q);

text_string{1} = sprintf(...
 'Zsup=%i   Zli=%2.2f   Zmm = %2.2f   alpha_z = %3.1f deg',...
                       Kw_factor.selected.Zsup,    ...
                       Kw_factor.selected.Zli,     ...
                       Kw_factor.selected.Zmm,     ...
                       Kw_factor.selected.alphze);

for itx = 1:length(Kw_factor.handles.ui_texthandle)
  set(Kw_factor.handles.ui_texthandle(itx),...
      'String',text_string{itx});
end;

eval([globvar,' = Kw_factor;'])
return;

%-----------------------------------------------------
%-----------------------------------------------------
function CB_change_lcm(varargin)

globvar = ['Kw_factor_',varargin{3}];
eval(['global ',globvar])
eval(['Kw_factor = ',globvar,';'])

if Kw_factor.control.table_normal < 0;
  return
end;

Ncvec = Kw_factor.data.Nc;
Nmvec = Kw_factor.data.Nm;
Qlgth = length(Ncvec);

if Kw_factor.LCM.lcm < 0 % the Kw table shown
  bt_labels = Kw_factor.Kw_table.LCM_string;
  Kw_factor.LCM.lcm = 1;
  set(Kw_factor.handles.ui_btnhandle(1),...
   'String',Kw_factor.LCM.string{2})
  set(Kw_factor.figures.main_figure,...
      'Name',Kw_factor.handles.figure_name{2})
elseif Kw_factor.LCM.lcm < 2 % the lcm table shown
  bt_labels = Kw_factor.Kw_table.q_facstring;
  Kw_factor.LCM.lcm = 2;
  set(Kw_factor.handles.ui_btnhandle(1),...
   'String',Kw_factor.LCM.string{3})
  set(Kw_factor.figures.main_figure,...
      'Name',Kw_factor.handles.figure_name{3})
elseif Kw_factor.LCM.lcm < 3 % the q table shown
  bt_labels = Kw_factor.Kw_table.Zsup_string;
  Kw_factor.LCM.lcm = 3;
  set(Kw_factor.handles.ui_btnhandle(1),...
   'String',Kw_factor.LCM.string{4})
  set(Kw_factor.figures.main_figure,...
      'Name',Kw_factor.handles.figure_name{4})
elseif Kw_factor.LCM.lcm < 4 % the Zsup table shown
  bt_labels = Kw_factor.Kw_table.Zli_string;
  Kw_factor.LCM.lcm = 4;
  set(Kw_factor.handles.ui_btnhandle(1),...
   'String',Kw_factor.LCM.string{5})
  set(Kw_factor.figures.main_figure,...
      'Name',Kw_factor.handles.figure_name{5})
elseif Kw_factor.LCM.lcm < 5 % the Zli table shown
  bt_labels = Kw_factor.Kw_table.Zmm_string;
  Kw_factor.LCM.lcm = 5;
  set(Kw_factor.handles.ui_btnhandle(1),...
   'String',Kw_factor.LCM.string{6})
  set(Kw_factor.figures.main_figure,...
      'Name',Kw_factor.handles.figure_name{6})
elseif Kw_factor.LCM.lcm < 6 % the alpha_z table
  bt_labels = Kw_factor.Kw_table.alphze_string;
  Kw_factor.LCM.lcm = 15;
  set(Kw_factor.handles.ui_btnhandle(1),...
   'String',Kw_factor.LCM.string{7})
  set(Kw_factor.figures.main_figure,...
      'Name',Kw_factor.handles.figure_name{7})
else 
  bt_labels = Kw_factor.Kw_table.Kw_string;
  Kw_factor.LCM.lcm = -1;
  set(Kw_factor.handles.ui_btnhandle(1),...
   'String',Kw_factor.LCM.string{1})
  set(Kw_factor.figures.main_figure,...
      'Name',Kw_factor.handles.figure_name{1})
end;

for iQ = 1:Qlgth;
  for ip = 1:length(Nmvec);
    set(Kw_factor.handles.ui_handle(iQ,ip),'String',bt_labels(iQ,ip));
  end;
end;

eval([globvar,' = Kw_factor;'])
return;

%-----------------------------------------------------
%-----------------------------------------------------
function CB_plot_Kwn(varargin);

globvar = ['Kw_factor_',varargin{3}];
eval(['global ',globvar])
eval(['Kw_factor = ',globvar,';'])

if Kw_factor.control.flag_enable<0
  return;
end;

if Kw_factor.selected.Nm == 0;
  return;
end;

if strcmpi(Kw_factor.machine.teeth,'Overlapping')
  plot_Kwn_overlapping(Kw_factor);
else
  plot_Kwn_nonoverlapping(Kw_factor);
end;

return;

%-----------------------------------------------------
%-----------------------------------------------------
function plot_Kwn_nonoverlapping(Kw_plot);

msp = [1:2:101];

ik = 1:length(msp);
onev(ik) = (-1).^(ik-1);

[Kw_ragot,Kw_skaar,void] = Kw_n_all(msp,Kw_plot.selected.Nc, ...
                    Kw_plot.selected.Z,Kw_plot.selected.Nm, ...
          Kw_plot.machine.no_phases,Kw_plot.machine.ph_rad);

titl = sprintf('Z = %i, P = %i, %s teeth wound',  ...
                           Kw_plot.selected.Z,  ...
                           Kw_plot.selected.PP, ...
                           Kw_plot.machine.teeth);

titl2=...
sprintf('K_w^{RAgot}; (-1)^{k-1}*K_w^{Skaar} (k=1,2,...)');


figure(Kw_plot.figures.Kwn_plot_figure);
clf
subplot(211)
plot(msp,Kw_ragot,'o-b');
hold on
plot(msp,Kw_skaar,'s-r');
legend('Ragot','Skaar')
ylabel('K_w');
title(titl);

subplot(212)
plot(msp,(Kw_ragot),'o-b');
hold on
plot(msp,onev.*(Kw_skaar),'s-r');
legend('Ragot','Skaar')
xlabel('Harmonic order');
ylabel('K_w');
title(titl2);

return

%-----------------------------------------------------
%-----------------------------------------------------
function plot_Kwn_overlapping(Kw_plot);

msp = [1:2:101];

Kw_ovr = Kw_n_overlapping(msp,Kw_plot.selected.PP, ...
          Kw_plot.selected.Z,Kw_plot.selected.q,   ...
          Kw_plot.machine.spertaup,                ...
          Kw_plot.machine.no_phases);

titl = sprintf('Z = %i, P = %i, %s windings',  ...
                           Kw_plot.selected.Z, ...
                           Kw_plot.selected.PP,...
                           Kw_plot.machine.teeth);

figure(Kw_plot.figures.Kwn_plot_figure);
clf
plot(msp,Kw_ovr,'o-b');
ylabel('K_w');
title(titl);

return

%-----------------------------------------------------
%-----------------------------------------------------
function CB_bar_Kwn(varargin);

globvar = ['Kw_factor_',varargin{3}];
eval(['global ',globvar])
eval(['Kw_factor = ',globvar,';'])

if Kw_factor.control.flag_enable<0
  return;
end;

if Kw_factor.selected.Nm == 0;
  return;
end;

if strcmpi(Kw_factor.machine.teeth,'Overlapping')
  bar_Kwn_overlapping(Kw_factor);
else
  bar_Kwn_nonoverlapping(Kw_factor);
end;

%-----------------------------------------------------
%-----------------------------------------------------
function CB_winding_conf(varargin);

globvar = ['Kw_factor_',varargin{3}];
eval(['global ',globvar])
eval(['Kw_factor = ',globvar,';'])

if Kw_factor.control.flag_enable<0
  return;
end;

Zmm    = Kw_factor.selected.Zmm;
Zsup   = Kw_factor.selected.Zsup;
Zgcd   = Kw_factor.selected.Zgcd;
alphze = Kw_factor.selected.alphze;
Zli    = Kw_factor.selected.Zli;
PP     = Kw_factor.selected.PP;
ZZ     = Kw_factor.selected.Z;
qq     = Kw_factor.selected.q;
teeth  = Kw_factor.machine.teeth;
no_phs = Kw_factor.machine.no_phases;
s_y    = Kw_factor.machine.spertaup;

if ZZ<1e-3; return;end;

% Only used with short pitched overlapping windings
no_layer=1;
if s_y<1;no_layer=2;end;

figt   = 'Winding configuration of one magnetic segment';
figtfr = 'Winding configuration of all the stator teeth';
fign   = sprintf('%s, Z=%i, P=%i, Zsup=%i, tgcd=%i, Zmm=%i',...
                figt,   ZZ,   PP,    Zsup,     Zgcd,   Zmm);
fignfr = sprintf('%s, Z=%i, P=%i, Zsup=%i, tgcd=%i, Zmm=%i',...
              figtfr,   ZZ,   PP,    Zsup,     Zgcd,   Zmm);

fignov = sprintf('%s, Z=%i, P=%i', figtfr, ZZ, PP);

%fignfr = sprintf('%s, Z=%i, P=%i, Zsup=%i, Zmm=%2.2f',figtfr,ZZ,PP,Zsup,Zmm);

if strcmpi(teeth,'Overlapping')
  phase_order = get_phase_order_overlapping(s_y,ZZ,PP,no_phs);

  plot_stator_slots(ZZ,qq,alphze,phase_order,teeth,no_layer,...
                   fignov,Kw_factor.figures.wind_conf_figure);
else
  phase_order = get_phase_order(Zmm,ZZ,alphze,teeth);

  if mod(Zmm,1) 
    plot_stator_slots(ZZ,qq,alphze,phase_order,teeth,[],fignfr,...
                   Kw_factor.figures.wind_conf_figure);
  elseif strcmpi(teeth,'Alternate') && mod(Zmm,2)
    plot_stator_slots(ZZ,qq,alphze,phase_order,teeth,[],fignfr,...
                   Kw_factor.figures.wind_conf_figure);
  else
    plot_stator_slots(ZZ,qq,alphze,phase_order,teeth,[],fignfr,...
                   Kw_factor.figures.wind_conf_figure);
  end;
end;

return;

%-----------------------------------------------------
%-----------------------------------------------------
function CB_legend(varargin);

globvar = ['Kw_factor_',varargin{3}];
eval(['global ',globvar])
eval(['Kw_factor = ',globvar,';'])

kwc = Kw_factor.control.kw_cut;
fst_lim = sprintf('< %1.2f ',kwc);
snd_lim = sprintf('%1.2f < 0.80 ',kwc);

btm_gap     = 2;
left_width  = 80;
right_width = 420;
left_pos    = 5;
right_pos   = left_pos+left_width;
text_height = 18;
lg_string_left = {'Z  '             ...
                  'P  '             ...
                  'Kw range '       ...
                  '---------------' ...
                  '> 0.95 '         ...
                  '0.90 - 0.95 '    ...
                  '0.85 - 0.90 '    ...
                  fst_lim           ...
                  '---------------' ...
                  'Fractional '     ...
                  'Odd '            ...
                  '=Toggle '        ...
                  'Kw1  '           ...
                  'lcm(Z,Nm)  '     ...
                  'q  '             ...
                  'Zsup  '          ...
                  'Zli  '           ...
                  'Zmm  '           ...
                  'alpha_z  '       ...
                  '---------------' ...
                  '=Push '          ...
                  '[Kw_n] '         ...
                  '[bar(Kw)] '      ...
                  '[Wind.conf.] '   ...
                  ' '               ...
                  '---------------'};

lg_string_right = {                                                   ...
'Number of slots'                                                     ...
'Number of pole pairs'                                                ...
'color  '                                                             ...
'-------------'                                                       ...
'red'                                                                 ...
'blue'                                                                ...
'magenta'                                                             ...
'inactive'                                                            ...
'-------------'                                                       ...
'Zmm: Black normal font'                                              ...
'Zmm when Alternate teeth wound: Black bold font'                     ...
'button='                                                             ...
'Fundamental winding factor'                                          ...
'Least common multiplier of Z and 2*P'                                ...
'Number of slots per pole and phase'                                  ...
'= Z-2*P; number of magnetic segments (symmetric or antisymmetric)'   ...
'= Z/Zsup; number of tooth required to cancel the cogging torque'     ...
'Number of consecutive slots per magnetic segment and phase'          ...
'Electric phase angle between two teeth'                              ...
'------------------------------------------------------------'        ...
'buttons='                                                            ...
'Show harmonic components of Kw, line plot'                           ...
'Show harmonic components of Kw, bar plot'                            ...
'Show winding configuration. '                                        ...
'If last phase diff. is 180deg => Antiperiodic'                       ...
'-------------------------------------------------------------------'};

ind_blk = find(strcmpi(lg_string_right(:),'black'));
ind_mag = find(strcmpi(lg_string_right(:),'magenta'));
ind_red = find(strcmpi(lg_string_right(:),'red'));
ind_blu = find(strcmpi(lg_string_right(:),'blue'));

no_fields = length(lg_string_left);
fig_geom = [20 150 left_width+right_width+left_pos ...
                  no_fields*text_height+4*btm_gap];

hor_pos(1)=btm_gap;
for ii = 2:no_fields;
  hor_pos(ii)=hor_pos(ii-1)+text_height;
end;

hf = figure(Kw_factor.figures.legend_figure);
clf
set(hf,'Position',fig_geom,                ...
  'Color',[0.92549 0.913725 0.847059],'Name',     ...
  'Legend','NumberTitle','off','ToolBar',          ...
  'none','MenuBar','none','Resize','off','Visible','off')

for ii = 1:no_fields;
legend_left_handle(ii) = ...
  uicontrol('Style','Text','String',lg_string_left{no_fields-ii+1},...
    'Position',[left_pos hor_pos(ii) left_width text_height],     ...
    'HorizontalAlignment','right','FontSize',10);
legend_right_handle(ii) = ...
  uicontrol('Style','Text','String',lg_string_right{no_fields-ii+1},...
    'Position',[right_pos hor_pos(ii) right_width text_height],     ...
    'HorizontalAlignment','left','FontSize',10);
end;

set(legend_right_handle(no_fields-ind_blk+1),'ForegroundColor','k',...
    'FontWeight','bold')
set(legend_right_handle(no_fields-ind_mag+1),'ForegroundColor','m',...
    'FontWeight','bold')
set(legend_right_handle(no_fields-ind_red+1),'ForegroundColor','r',...
    'FontWeight','bold')
set(legend_right_handle(no_fields-ind_blu+1),'ForegroundColor','b',...
    'FontWeight','bold')

set(hf,'visible','on')
return;

%-----------------------------------------------------
%-----------------------------------------------------
function CB_legend2(varargin);

globvar = ['Kw_factor_',varargin{3}];
eval(['global ',globvar])
eval(['Kw_factor = ',globvar,';'])

kwc = Kw_factor.control.kw_cut;
fst_lim = sprintf('< %1.2f ',kwc);
snd_lim = sprintf('%1.2f < 0.80 ',kwc);

btm_gap     = 2;
left_width  = 80;
right_width = 400;
left_pos    = 5;
right_pos   = left_pos+left_width;
text_height = 18;
lg_string_left = {'Z  '             ...
                  'P  '             ...
                  'Kw range '       ...
                  '---------------' ...
                  '> 0.95 '         ...
                  '0.90 - 0.95 '    ...
                  '0.85 - 0.90 '    ...
                  fst_lim           ...
                  '---------------' ...
                  '=Push '          ...
                  '[Kw_n] '         ...
                  '[bar(Kw)] '      ...
                  '[Wind.conf.] '   ...
                  ' '               ...
                  '---------------'};

lg_string_right = {                                               ...
'Number of slots'                                                 ...
'Number of pole pairs'                                            ...
'color           Black: fractional Zmm'                           ...
'-------------'                                                   ...
'red'                                                             ...
'blue'                                                            ...
'magenta'                                                         ...
'inactive'                                                        ...
'-------------'                                                   ...
'Button='                                                         ...
'Show harmonic components of Kw, line plot'                       ...
'Show harmonic components of Kw, bar plot'                        ...
'Show winding configuration. '                                    ...
'If last phase diff. is 180deg => Antiperiodic'                   ...
'-------------------------------------------------------------------'};

ind_blk = find(strcmpi(lg_string_right(:),'black'));
ind_mag = find(strcmpi(lg_string_right(:),'magenta'));
ind_red = find(strcmpi(lg_string_right(:),'red'));
ind_blu = find(strcmpi(lg_string_right(:),'blue'));

no_fields = length(lg_string_left);
fig_geom = [20 150 left_width+right_width+left_pos ...
                  no_fields*text_height+4*btm_gap];

hor_pos(1)=btm_gap;
for ii = 2:no_fields;
  hor_pos(ii)=hor_pos(ii-1)+text_height;
end;

hf = figure(Kw_factor.figures.legend_figure);
clf
set(hf,'Position',fig_geom,                ...
  'Color',[0.92549 0.913725 0.847059],'Name',     ...
  'Legend','NumberTitle','off','ToolBar',          ...
  'none','MenuBar','none','Resize','off','Visible','off')

for ii = 1:no_fields;
legend_left_handle(ii) = ...
  uicontrol('Style','Text','String',lg_string_left{no_fields-ii+1},...
    'Position',[left_pos hor_pos(ii) left_width text_height],     ...
    'HorizontalAlignment','right','FontSize',10);
legend_right_handle(ii) = ...
  uicontrol('Style','Text','String',lg_string_right{no_fields-ii+1},...
    'Position',[right_pos hor_pos(ii) right_width text_height],     ...
    'HorizontalAlignment','left','FontSize',10);
end;

set(legend_right_handle(no_fields-ind_blk+1),'ForegroundColor','k',...
    'FontWeight','bold')
set(legend_right_handle(no_fields-ind_mag+1),'ForegroundColor','m',...
    'FontWeight','bold')
set(legend_right_handle(no_fields-ind_red+1),'ForegroundColor','r',...
    'FontWeight','bold')
set(legend_right_handle(no_fields-ind_blu+1),'ForegroundColor','b',...
    'FontWeight','bold')

set(hf,'visible','on')
return;

%-----------------------------------------------------
%-----------------------------------------------------
function CB_Quitall(varargin);

globvar = ['Kw_factor_',varargin{3}];
eval(['global ',globvar])
eval(['Kw_factor = ',globvar,';'])

disp('Goodbye !!')
 
for i_fld = 1:length(Kw_factor.all_figure_names)
  if ishandle(eval(Kw_factor.all_figure_names{i_fld}))
    delete(eval(Kw_factor.all_figure_names{i_fld}))
  end;
end;

clear Kw_factor
eval(['clear global ',globvar])

return

% ==== END OF CALLBACKS ===========================================
% =================================================================

%-----------------------------------------------------
%-----------------------------------------------------
function bar_Kwn_nonoverlapping(Kw_plot);
msp = [1:2:31];

pp   = Kw_plot.selected.PP;
Nc   = Kw_plot.selected.Nc;
Ns   = Kw_plot.selected.Z;
Nm   = Kw_plot.selected.Nm;
noph = Kw_plot.machine.no_phases;
phr  = Kw_plot.machine.ph_rad;

tph  = gcd(Nc,pp);
qph  = Nc./tph/noph;
alph = 2*pi/Nc*tph;

[Kw_ragot,Kw_skaar,Kw_star] =               ...
    Kw_n_all(msp,Kw_plot.selected.Nc,       ...
    Kw_plot.selected.Z,Kw_plot.selected.Nm, ...
    Kw_plot.machine.no_phases,              ...
    Kw_plot.machine.ph_rad);

for ik = 1:length(msp)    
  text_str{ik} = sprintf('%1.3f%',Kw_ragot(ik));
  text_str2{ik} = sprintf('%1.3f%',abs(Kw_ragot(ik)));
end;

Kw=Kw_ragot;
text_verp = max(Kw) + 0.05.*max(Kw);

title_text = sprintf('Z = %i, P = %i, %s teeth wound',  ...
                                 Kw_plot.selected.Z,  ...
                                 Kw_plot.selected.PP, ...
                                 Kw_plot.machine.teeth);

plot_positve_only = -1;
if plot_positve_only>0
  figure(Kw_plot.figures.Kwn_bar_figure);
  clf
  bar(msp,abs(Kw_ragot),0.6,'k');
  hold on
  bar(msp,abs(Kw_skaar),0.3,'r');
  bar(msp,abs(Kw_star),0.1,'g');
  set(gca,'fontweight','bold')
  xlabel('Harmonic order');
  ylabel('|K_w|');
  title(title_text);
  for ik = 1:length(msp)
    ht(ik)=text(msp(ik),text_verp,text_str2{ik});
    set(ht(ik),'FontSize',8,'fontweight','bold','rotation',90)
  end;
  set(gca,'xtick',msp)
  legend('Ragot','Skaar','Bianchi','location','best')
  ylim([0 max(Kw)+0.2.*max(Kw)])
  xlim([0 msp(end)+1])
else
  figure(Kw_plot.figures.Kwn_bar_figure);
  clf
  subplot(211)
  bar(msp,Kw_ragot,0.6,'k');
  hold on
  bar(msp,Kw_skaar,0.3,'r');
  bar(msp,Kw_star,0.1,'g');
  set(gca,'fontweight','bold')
  ylabel('K_w');
  title(title_text);
  for ik = 1:length(msp)
    ht(ik)=text(msp(ik)-0.5,text_verp,text_str{ik});
    set(ht(ik),'FontSize',8,'fontweight','bold')
  end;
  set(gca,'xtick',msp)
  ylim([min(Kw)-0.1.*abs(min(Kw)) max(Kw)+0.2.*max(Kw)])
  hl = legend('Ragot','Skaar','Bianchi','location','best');
  set(hl,'fontsize',8,'location','south')

  subplot(212)
  bar(msp,abs(Kw_ragot),0.6,'k');
  hold on
  bar(msp,abs(Kw_skaar),0.3,'r');
  bar(msp,abs(Kw_star),0.1,'g');
  set(gca,'fontweight','bold')
  xlabel('Harmonic order');
  ylabel('|K_w|');
  for ik = 1:length(msp)
    ht(ik)=text(msp(ik)-0.5,text_verp,text_str2{ik});
    set(ht(ik),'FontSize',8,'fontweight','bold')
  end;
  set(gca,'xtick',msp)
  legend('Ragot','Skaar','Bianchi','location','best')
  ylim([0 max(Kw)+0.2.*max(Kw)])
end;
return

%-----------------------------------------------------
%-----------------------------------------------------
function bar_Kwn_overlapping(Kw_plot);

msp = [1:2:31];

Kw_ovr = Kw_n_overlapping(msp,Kw_plot.selected.PP, ...
          Kw_plot.selected.Z,Kw_plot.selected.q,   ...
          Kw_plot.machine.spertaup,                ...
          Kw_plot.machine.no_phases);

titl=sprintf('Z = %i, P = %i, s/tau_p = %1.3f, %s windings', ...
                           Kw_plot.selected.Z,       ...
                           Kw_plot.selected.PP,      ...
                           Kw_plot.machine.spertaup, ...
                           Kw_plot.machine.teeth);

text_verp = max(Kw_ovr) + 0.05.*max(Kw_ovr);
for ik = 1:length(msp)
  text_str{ik} = sprintf('%1.3f%',abs(Kw_ovr(ik)));
end;

figure(Kw_plot.figures.Kwn_bar_figure);
clf
bar(msp,abs(Kw_ovr),0.2,'b');
for ik = 1:length(msp)
  ht(ik)=text(msp(ik)-0.5,text_verp,text_str{ik});
  set(ht(ik),'FontSize',8,'fontweight','bold')
end;
ylim([0 max(Kw_ovr)+0.2.*max(Kw_ovr)])
set(gca,'xtick',msp)
ylabel('|K_w|');
title(titl);

return

%-----------------------------------------------------
%-----------------------------------------------------
function [Kw_ragot,Kw_skaar,Kw_star] = ...
             Kw_n_all(ms,Nc,Ns,Nm,no_phases,ph_spread);

pp = Nm/2;

zz       = Nc./gcd(Nc,Nm.*no_phases);
Kd1      = sin(ms.*ph_spread./2);
Kd2      = zz.*sin(ms.*ph_spread./(2.*zz));
Kd_skaar = Kd1./Kd2;
gammas   = pi*Nm./Ns;
epsilon  = pi-gammas;
Kp_skaar = cos(ms.*epsilon./2);
Kp_zhu   = sin(ms.*Nm/2.*pi./Ns);
Kw_skaar = Kd_skaar.*Kp_skaar;
Kw_ragot = Kd_skaar.*Kp_zhu;

tph  = gcd(Nc,pp);
qph  = Nc./tph/no_phases;
alph = 2*pi/Nc*tph;

if mod(qph,2)
  Kd_star = sin(ms.*qph.*alph/4)./(qph.*sin(ms.*alph/4));
else
  Kd_star = sin(ms.*qph.*alph/4)./(qph/2.*sin(ms.*alph/2));
end;

yph  = max([round(Ns./Nm) 1]);
sgph = ms*pi.*Nm.*yph/Ns/2;
Kp_star = sin(sgph);
Kw_star = Kd_star.*Kp_star;

return;

%-----------------------------------------------------
%-----------------------------------------------------
% Calculates the winding factor overlapping winding
%
function Kw_out=Kw_n_overlapping(msp,PP,Qs,qsmall,s_y,no_phases);

Kpv    = sin(msp.*s_y.*pi/2);
vpiQ   = PP*msp.*pi./Qs;
Kdv    = sin(qsmall.*vpiQ)./(qsmall.*sin(vpiQ));
Kw_out = Kpv.*Kdv;

return;

%-----------------------------------------------------
%-----------------------------------------------------
function [phase_order,alphv]=make_winding_Zmmfrac(ZZ,alphze,wind);


df_var = 1e-11;

ph_opt = [   0   60  120  180  240  300  360];
ph_str = {'A+' 'C-' 'B+' 'A-' 'C+' 'B-' 'A+'};

phase_order = find_opt_phase(ph_opt,ph_str,alphze,ZZ,wind);

Algh = length(cell2mat(strfind(phase_order,'A')));
Blgh = length(cell2mat(strfind(phase_order,'B')));
Clgh = length(cell2mat(strfind(phase_order,'C')));
lgh_diff = [abs(Algh-Blgh) abs(Algh-Clgh) abs(Blgh-Clgh)];


Aplus  = find(strcmpi(phase_order(:),'A+'));
Aminus = find(strcmpi(phase_order(:),'A-'));
Bplus  = find(strcmpi(phase_order(:),'B+'));
Bminus = find(strcmpi(phase_order(:),'B-'));
Cplus  = find(strcmpi(phase_order(:),'C+'));
Cminus = find(strcmpi(phase_order(:),'C-'));

Phplus = [length(Aplus) length(Bplus) length(Cplus)];
Phmins = [length(Aminus) length(Bminus) length(Cminus)];

if ~isempty(find(lgh_diff)) 
  clear lgh_diff phase_order 
  ph_opt_vp = ph_opt+df_var;
  phase_order = find_opt_phase(ph_opt_vp,ph_str,alphze,ZZ,wind);
  Algh = length(cell2mat(strfind(phase_order,'A')));
  Blgh = length(cell2mat(strfind(phase_order,'B')));
  Clgh = length(cell2mat(strfind(phase_order,'C')));
  lgh_diff = [abs(Algh-Blgh) abs(Algh-Clgh) abs(Blgh-Clgh)];
  Aplus  = find(strcmpi(phase_order(:),'A+'));
  Aminus = find(strcmpi(phase_order(:),'A-'));
  Bplus  = find(strcmpi(phase_order(:),'B+'));
  Bminus = find(strcmpi(phase_order(:),'B-'));
  Cplus  = find(strcmpi(phase_order(:),'C+'));
  Cminus = find(strcmpi(phase_order(:),'C-'));
  Phplus = [length(Aplus) length(Bplus) length(Cplus)];
  Phmins = [length(Aminus) length(Bminus) length(Cminus)];
end;

if ~isempty(find(lgh_diff))
  clear lgh_diff phase_order 
  ph_opt_vp = ph_opt-df_var;
  phase_order = find_opt_phase(ph_opt_vp,ph_str,alphze,ZZ,wind);
  Algh = length(cell2mat(strfind(phase_order,'A')));
  Blgh = length(cell2mat(strfind(phase_order,'B')));
  Clgh = length(cell2mat(strfind(phase_order,'C')));
  lgh_diff = [abs(Algh-Blgh) abs(Algh-Clgh) abs(Blgh-Clgh)];
  Aplus  = find(strcmpi(phase_order(:),'A+'));
  Aminus = find(strcmpi(phase_order(:),'A-'));
  Bplus  = find(strcmpi(phase_order(:),'B+'));
  Bminus = find(strcmpi(phase_order(:),'B-'));
  Cplus  = find(strcmpi(phase_order(:),'C+'));
  Cminus = find(strcmpi(phase_order(:),'C-'));
  Phplus = [length(Aplus) length(Bplus) length(Cplus)];
  Phmins = [length(Aminus) length(Bminus) length(Cminus)];
end;

if ~isempty(find(lgh_diff))|| abs(diff(diff(Phplus)))>1e-3
  disp('Could not find a balanced winding configuration!');
  phase_order = {''};
  return
end;

order_ph = -1;
% Order so that the phase order does not end in A-phase
if order_ph > 0
  ph_ord = phase_order;
  mvz    = modv;
  while findstr(phase_order{end},'A');
    ph_ord{1}     = phase_order{end};
    ph_ord(2:end) = phase_order(1:end-1);
    phase_order   = ph_ord;
    mvz(1)        = modv(end);
    mvz(2:end)    = modv(1:end-1);
    modv          = mvz;
  end
end
return

%-----------------------------------------------------
%-----------------------------------------------------
function phase_order = find_opt_phase(ph_opt,ph_str,alpz,ZZ,wind);

alphv = cumsum(ones(ZZ,1)*alpz);
modv  = mod(alphv,360);

phase_order{1} = 'A+';
if strcmpi(wind,'Alternate')
  ith = 2;
  for ii = 3:2:ZZ-1;
    phdif           = modv(ii-1)-ph_opt;
    [phval,phind]   = min(abs(phdif));
    phase_order{ith} = ph_str{phind};
    ith=ith+1;
  end;
else
  for ii = 2:ZZ;
    phdif           = modv(ii-1)-ph_opt;
    [phval,phind]   = min(abs(phdif));
    phase_order{ii} = ph_str{phind};
  end;
end;

return;

%-----------------------------------------------------
%-----------------------------------------------------
function plot_stator_slots(Zli,qq,alphz,phase_order,how_wound,no_layer,...
                           figname,figno);

if isempty(cell2mat(phase_order))
  disp('Could not find a proper winding configuration!')
  if ishandle(figno); close(figno); end
  return;
end;

no_phases = 3;

alvec = cumsum(alphz.*ones(ceil(Zli),1));
alpvec = mod(alvec,360);
for ij = 1:Zli
  alphtx{ij} = sprintf('%3.0f',alpvec(ij));
end;
%alphtx{end} = {''};% Dont text the last 0-phase diff.

phase_fontsize = 10;
alph_fontsize  = 8;
the_wd = 1/2;
if Zli > 60
  phase_fontsize = 6;
  alph_fontsize  = 6;
  the_wd = 1/2.5;
elseif Zli > 35
  phase_fontsize = 6;
  alph_fontsize  = 6;
  the_wd = 1/2;
elseif Zli > 15
  phase_fontsize = 8;
  alph_fontsize  = 6;
  the_wd = 1/1.8;
end;

slot_btm  = 0.9;
tooth_tip = 0.3;
teeth_width = the_wd/Zli;
slot_width  = (1-the_wd)/Zli;

wnd_y1 = 0.5*(slot_btm+tooth_tip)-0.15*0.5*(slot_btm+tooth_tip);
wnd_y2 = 0.5*(slot_btm+tooth_tip)-0.075*0.5*(slot_btm+tooth_tip);
wnd_y3 = 0.5*(slot_btm+tooth_tip);
wnd_y4 = 0.5*(slot_btm+tooth_tip)+0.075*0.5*(slot_btm+tooth_tip);
wnd_y5 = 0.5*(slot_btm+tooth_tip)+0.15*0.5*(slot_btm+tooth_tip);

thtext_y1  = 1.1;
thtext_y2  = 0.15;
thtext_y3  = 0.32;

phmat = cell2mat(phase_order);
phord = phmat(1:2:end-1);
sgord = phmat(2:2:end);
Ainds = strfind(phord,'A');
Binds = strfind(phord,'B');
Cinds = strfind(phord,'C');
plinds = strfind(sgord,'+');
mninds = strfind(sgord,'-');

colvec = cell(length(phase_order),1);
for ii = 1:length(Ainds)
  colvec{Ainds(ii)} = 'b';
  colvec{Binds(ii)} = 'r';
  colvec{Cinds(ii)} = 'g';
end;

cl_bdr  = 0.075;
tx_h_sh = 0.25;
ph_h_sh = 0.42;
thpos   = 0;
for ii = 1:Zli;
  ths1{ii}  = thpos+[0 0];
  ths2{ii}  = [tooth_tip slot_btm];
  ths3{ii}  = thpos+teeth_width+[0 0];
  sls1{ii}  = [ths3{ii}(1) ths3{ii}(1)+slot_width];
  ccx{ii}   = [thpos-cl_bdr*teeth_width ...
               thpos+teeth_width+cl_bdr*teeth_width];
  ccy1{ii}  = [wnd_y1 wnd_y1];
  ccy2{ii}  = [wnd_y2 wnd_y2];
  ccy3{ii}  = [wnd_y3 wnd_y3];
  ccy4{ii}  = [wnd_y4 wnd_y4];
  ccy5{ii}  = [wnd_y5 wnd_y5];
  ptch1{ii} = [ths1{ii}(1) ths3{ii}(1)  ths3{ii}(1) ths1{ii}(1)];
  ptch2{ii} = [tooth_tip tooth_tip slot_btm slot_btm];
  thtext_x(ii) = mean([ths1{ii}(1) ths3{ii}(1)])-tx_h_sh*teeth_width;
  phtext_x(ii) = ths3{ii}(1)+slot_width/2;
  thpos = thpos+slot_width+teeth_width;
end;


if strcmpi(how_wound,'Overlapping');
%thtext_x = thtext_x - teeth_width;
%qq = min(find(diff(Ainds)>1.5));
PP   = Zli/2/no_phases/qq;
taum = (slot_width+teeth_width);
taup = Zli/2/PP*taum;

if no_layer > 1.5;
  idw = 1;
  for ii =1:Zli
    iup = idw+1;
    if strcmpi(phase_order{ii}(1:2),'A+');Aplus(idw)=ii;end;
    if strcmpi(phase_order{ii}(3:4),'A-');Amins(iup)=ii;end;

    if strcmpi(phase_order{ii}(1:2),'B+');Bplus(idw)=ii;end;
    if strcmpi(phase_order{ii}(3:4),'B-');Bmins(iup)=ii;end;

    if strcmpi(phase_order{ii}(1:2),'C+');Cplus(idw)=ii;end;
    if strcmpi(phase_order{ii}(3:4),'C-');Cmins(iup)=ii;end;
    idw = iup+1;
  end;
  Aplus = Aplus(find(Aplus));
  Amins = Amins(find(Amins));
  Bplus = Bplus(find(Bplus));
  Bmins = Bmins(find(Bmins));
  Cplus = Cplus(find(Cplus));
  Cmins = Cmins(find(Cmins));
  [Aplus,iAp] = sort(Aplus);
  Amins       = Amins(iAp);
  [Bplus,iBp] = sort(Bplus);
  Bmins       = Bmins(iBp);
  [Cplus,iCp] = sort(Cplus);
  Cmins       = Cmins(iCp);
else
  Aplus = find(strcmp(phase_order,'A+'));
  Amins = find(strcmp(phase_order,'A-'));
  Bplus = find(strcmp(phase_order,'B+'));
  Bmins = find(strcmp(phase_order,'B-'));
  Cplus = find(strcmp(phase_order,'C+'));
  Cmins = find(strcmp(phase_order,'C-'));
end;

lghpp_A  = 0;
lghpp_B  = 0;
lghpp_C  = 0;
orig_lgh = length(Aplus);

if ~isempty(find(Amins-Aplus<0))
  [Aplus,Amins] = make_periodic_winding(Zli,Aplus,Amins);
  lghpp_A = (length(Aplus)-orig_lgh)/qq;
end
if ~isempty(find(Bmins-Bplus<0))
  [Bplus,Bmins] = make_periodic_winding(Zli,Bplus,Bmins);
  lghpp_B = (length(Bplus)-orig_lgh)/qq;
end
if ~isempty(find(Cmins-Cplus<0))
  [Cplus,Cmins] = make_periodic_winding(Zli,Cplus,Cmins);
  lghpp_C = (length(Cplus)-orig_lgh)/qq;
end

txt_gap = 0.05;
topmax  = slot_btm-0.05*0.5*(slot_btm+tooth_tip);
ygap    = (topmax-thtext_y3-txt_gap)/(no_phases*qq*no_layer+no_phases-1);
cl_bdr  = 0.075;
tx_h_sh = 0.25;
ph_h_sh = 0.42;
thpos   = 0;

wnd_yA = topmax;
wnd_yB = wnd_yA-qq*ygap*no_layer-ygap;
wnd_yC = wnd_yB-qq*ygap*no_layer-ygap;

iin = 1;
for ip = 1:PP+lghpp_A;
  wnd_A = wnd_yA;
  for iq = 1:qq;
    ccyA{iq,ip} = [wnd_A wnd_A];
    ccxA{iq,ip} = [(Aplus(iin)-1)*taum-0.5.*slot_width ...
               (Amins(iin)-1)*taum-0.5*slot_width];
    wnd_A = wnd_A - ygap;
    iin = iin+1;
  end;
end;

iin = 1;
for ip = 1:PP+lghpp_B;
  wnd_B = wnd_yB;
  for iq = 1:qq;
    ccyB{iq,ip} = [wnd_B wnd_B];
    ccxB{iq,ip} = [(Bplus(iin)-1)*taum-0.5.*slot_width ...
               (Bmins(iin)-1)*taum-0.5*slot_width];
    wnd_B = wnd_B - ygap;
    iin = iin+1;
  end;
end;

iin = 1;
for ip = 1:PP+lghpp_C;
  wnd_C = wnd_yC;
  for iq = 1:qq
    ccyC{iq,ip} = [wnd_C wnd_C];
    ccxC{iq,ip} = [(Cplus(iin)-1)*taum-0.5.*slot_width ...
               (Cmins(iin)-1)*taum-0.5*slot_width];
    wnd_C = wnd_C - ygap;
    iin = iin+1;
  end;
end;

end;

lnwd = 1.5;
tooth_col =  [0.4 0.4 0.4];
figure(figno);
clf
set(figno,'Color','White','position',[50 600 700 100], ...
'name',figname,'numbertitle','off','toolbar','none')
axis on
set(gca,'position',[0.01 0 1 1])
for ii = 1:Zli;
  hold on
  hf = patch(ptch1{ii},ptch2{ii},tooth_col);
end;
hf2 = patch([-slot_width sls1{ii}(2) sls1{ii}(2) -slot_width], ...
            [slot_btm-0.01 slot_btm-0.01 1 1],tooth_col);
set(hf2,'edgecolor',tooth_col)
xlim([-slot_width 1.05])
ylim([0.0 1.2])


for ii = 1:Zli;
  htx2 = text(thtext_x(ii),thtext_y2,num2str(ii));
  set(htx2,'fontweight','bold','fontsize',phase_fontsize)
  htx2 = text(phtext_x(ii),thtext_y3,alphtx{ii});
  set(htx2,'fontweight','bold','color','k','fontsize',...
      alph_fontsize,'rotation',90)
end;
axis off

if isempty(phmat);  return; end;

if strcmpi(how_wound,'All');
  for ii = 1:Zli;
    cl1 = line(ccx{ii},ccy1{ii});
    cl2 = line(ccx{ii},ccy2{ii});
    cl3 = line(ccx{ii},ccy3{ii});
    cl4 = line(ccx{ii},ccy4{ii});
    cl5 = line(ccx{ii},ccy5{ii});
    if isempty(colvec{ii})
      disp('Could not find a balanced configuration!')
      return;
    end;
    set(cl1,'color',colvec{ii},'linewidth',lnwd)
    set(cl2,'color',colvec{ii},'linewidth',lnwd)
    set(cl3,'color',colvec{ii},'linewidth',lnwd)
    set(cl4,'color',colvec{ii},'linewidth',lnwd)
    set(cl5,'color',colvec{ii},'linewidth',lnwd)
    htx1 = text(thtext_x(ii),thtext_y1,phase_order{ii});
    set(htx1,'fontweight','bold','color',colvec{ii},...
      'fontsize',phase_fontsize)
  end;
elseif strcmpi(how_wound,'Alternate');
  iind = 1;
  for ii = 1:Zli/2;
    cl1 = line(ccx{iind},ccy1{iind});
    cl2 = line(ccx{iind},ccy2{iind});
    cl3 = line(ccx{iind},ccy3{iind});
    cl4 = line(ccx{iind},ccy4{iind});
    cl5 = line(ccx{iind},ccy5{iind});
    if isempty(colvec{ii})
      disp('Could not find a balanced configuration!')
      return;
    end;
    set(cl1,'color',colvec{ii},'linewidth',lnwd)
    set(cl2,'color',colvec{ii},'linewidth',lnwd)
    set(cl3,'color',colvec{ii},'linewidth',lnwd)
    set(cl4,'color',colvec{ii},'linewidth',lnwd)
    set(cl5,'color',colvec{ii},'linewidth',lnwd)
    htx1 = text(thtext_x(iind),thtext_y1,phase_order{ii});
    set(htx1,'fontweight','bold','color',colvec{ii},...
      'fontsize',phase_fontsize)
    iind=iind+2;
  end;
else
  disp('Overlapping winding')
  for ip = 1:size(ccxA,2)
    for iq = 1:size(ccxA,1)
      hlA = line(ccxA{iq,ip},ccyA{iq,ip});
      cmA1 = plot(ccxA{iq,ip}(1),ccyA{iq,ip}(1),'o');
      if ccxA{iq,ip}(2)<Zli*taum-0.5*slot_width
        cmA2 = plot(ccxA{iq,ip}(2),ccyA{iq,ip}(2),'o');
      end;
      set(hlA,'color','b','linewidth',lnwd)
      set(cmA1,'linewidth',2,'markeredge','b','markersize',6)
      set(cmA2,'markerface','b','markeredge','b','markersize',6)
    end; 
  end;
  for ip = 1:size(ccxB,2)
    for iq = 1:size(ccxB,1)
      hlB = line(ccxB{iq,ip},ccyB{iq,ip});
      cmB1 = plot(ccxB{iq,ip}(1),ccyB{iq,ip}(1),'o');
      if ccxB{iq,ip}(2)<Zli*taum-0.5*slot_width
        cmB2 = plot(ccxB{iq,ip}(2),ccyB{iq,ip}(2),'o');
      end;
      set(hlB,'color','r','linewidth',lnwd)
      set(cmB1,'linewidth',2,'markeredge','r','markersize',6)
      set(cmB2,'markerface','r','markeredge','r','markersize',6)
    end; 
  end;
  for ip = 1:size(ccxC,2)
    for iq = 1:size(ccxC,1)
      hlC = line(ccxC{iq,ip},ccyC{iq,ip});
      cmC1 = plot(ccxC{iq,ip}(1),ccyC{iq,ip}(1),'o');
      if ccxC{iq,ip}(2)<Zli*taum-0.5*slot_width
        cmC2 = plot(ccxC{iq,ip}(2),ccyC{iq,ip}(2),'o');
      end;
      set(cmC1,'linewidth',2,'markeredge','g','markersize',6)
      set(cmC2,'markerface','g','markeredge','g','markersize',6)
      set(hlC,'color','g','linewidth',lnwd)
    end;
  end;
end;
return;

%-----------------------------------------------------
%-----------------------------------------------------
function phase_order = get_phase_order(Zmm,ZZ,alphze,teeth);

if strcmpi(teeth,'Alternate')
  if abs(mod(Zmm,2))>1e-6;
    if abs(mod(ZZ/(Zmm*2*3),1))>1e-6;%Test if possible
      disp('Could not find a valid winding configuration !! ');
      phase_order = {''};
      return;
    end;
  end;
end;

phase_order = make_winding_Zmmfrac(ZZ,alphze,teeth);

return;

%-----------------------------------------------------
%-----------------------------------------------------
function phase_order = get_phase_order_overlapping(s_y,ZZ,PP,no_phs);

phase_order = cell(1,ZZ);

qq = ZZ/2/PP/no_phs;
if mod(qq,1)>1e-6;
  disp('Not an integral slot winding!')
  return;
end;

y120  = ZZ/no_phs/PP;
y240  = 2*y120;

yq       = ZZ/2/PP;
yq_short = ZZ/2/PP*s_y;
shorted  = yq - yq_short;

if mod(yq,1)>1e-6;
  disp('Not an integral slot winding!')
  return;
end;

indA1 = 1;
pstr = indA1;
ipstr = indA1;
ipend = pstr-1+qq;
for ip = 1:PP;
  pend = pstr-1+qq;
  ipAp(ipstr:ipend) = pstr:pend;
  ipAm(ipstr:ipend) = ipAp(ipstr:ipend)+yq;
  ipBp(ipstr:ipend) = ipAp(ipstr:ipend)+y120;
  ipBm(ipstr:ipend) = ipBp(ipstr:ipend)+yq;
  ipCp(ipstr:ipend) = ipBp(ipstr:ipend)+y120;
  ipCm(ipstr:ipend) = ipCp(ipstr:ipend)+yq;
  pstr  = pstr+ZZ/PP;
  ipstr = ipend+1;
  ipend = ipstr-1+qq;
end;

indAll = [ipAp' ipAm' ipBp' ipBm' ipCp' ipCm'];

ind_1tour         = find(indAll>ZZ);
indAll(ind_1tour) = abs(ZZ-indAll(ind_1tour));

phase_orderA = cell(1,ZZ);
phase_orderB = cell(1,ZZ);
phase_orderC = cell(1,ZZ);

for iph = 1:size(indAll,1)
  phase_order{indAll(iph,1)} = 'A+';
  phase_order{indAll(iph,2)} = 'A-';
  phase_order{indAll(iph,3)} = 'B+';
  phase_order{indAll(iph,4)} = 'B-';
  phase_order{indAll(iph,5)} = 'C+';
  phase_order{indAll(iph,6)} = 'C-';
end;
% Make a double layer winding with 2 times coils if short-pitched
if shorted>1e-2
  for ipz = 1:ZZ
    phase_order_dw{ipz} = '**';
    phase_order_up{ipz} = '**';
  end;
  for iph = 1:size(indAll,1)
    phase_order_dw{indAll(iph,1)} = 'A+';
    phase_order_up{indAll(iph,2)} = 'A-';
    phase_order_dw{indAll(iph,3)} = 'B+';
    phase_order_up{indAll(iph,4)} = 'B-';
    phase_order_dw{indAll(iph,5)} = 'C+';
    phase_order_up{indAll(iph,6)} = 'C-';
  end;
  phase_order_up=[phase_order_up(1+shorted:end) phase_order_up(1:1+shorted-1)];
  phase_order = cell(1,ZZ);
  for ii = 1:ZZ;
    phase_order{ii} = [phase_order_dw{ii} phase_order_up{ii}];
  end;
end;
return

%-----------------------------------------------------
%-----------------------------------------------------
function [Ap_out,Am_out] = make_periodic_winding(ZZ,Apl,Amn);

ind_inv         = find(Amn<Apl(1));
mins_ovr        = Amn(ind_inv);
algh            = length(Apl);
ilgh            = length(mins_ovr);
al1             = algh+1;
il1             = ilgh+1;
Ap_out          = zeros(1,algh+ilgh);
Am_out          = zeros(1,algh+ilgh);
Am_out(1:algh)  = Amn;
Am_out(al1:end) = ZZ+1.5;
Ap_out(il1:end) = Apl;
Ap_out(ind_inv) = -0.1;

return;

%-----------------------------------------------------
%-----------------------------------------------------
function [Kw_factor] = form_figures(Kw_factor,wind);

% The figure handles
Kw_factor.all_figure_names = {             ...
 'Kw_factor.figures.main_figure'       ...
 'Kw_factor.figures.Kwn_plot_figure'   ...
 'Kw_factor.figures.Kwn_bar_figure'    ...
 'Kw_factor.figures.wind_conf_figure'  ...
 'Kw_factor.figures.MMF_figure'        ...
 'Kw_factor.figures.MMFprofile_figure' ...
 'Kw_factor.figures.legend_figure'     ...
 };

if strcmpi(wind,'All')
  start_figno = 80001;% The number of the first figure
elseif strcmpi(wind,'Alternate')
  start_figno = 80101;% The number of the first figure
else
  start_figno = 80201;% The number of the first figure
end;

ind_fig     = 0;
for i_fig = 1:length(Kw_factor.all_figure_names)
  fig_no  =  start_figno+ind_fig; 
  eval([Kw_factor.all_figure_names{i_fig},'= fig_no;'])
  ind_fig = ind_fig+1;
end;

return

% ==============================================================
% END OF PROGRAM ===============================================
% PN / 9 / 2010  ===============================================
% ==============================================================
