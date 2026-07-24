% EX NO:1
% Butterworth IIR High-Pass Filter
% Design and Analysis using MATLAB

clc;
clear;
close all;

%% Filter Specifications
Fs  = 10000;      % Sampling Frequency (Hz)
Fp  = 3000;       % Passband Frequency (Hz)
Fst = 2000;       % Stopband Frequency (Hz)
Rp  = 1;          % Passband Ripple (dB)
Rs  = 60;         % Stopband Attenuation (dB)

%% Normalize Frequencies
Wp = Fp/(Fs/2);
Ws = Fst/(Fs/2);

%% Determine Minimum Filter Order
[N,Wn] = buttord(Wp,Ws,Rp,Rs);

%% Design Butterworth High-Pass Filter
[b,a] = butter(N,Wn,'high');

%% Display Output
fprintf('Minimum Filter Order (N) = %d\n',N);
fprintf('Cutoff Frequency (Wn) = %.4f\n',Wn);

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Objective 2 : Magnitude & Phase Response
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
figure;
freqz(b,a,1024);
title('Magnitude and Phase Response');

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Objective 3 : Impulse Response
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
figure;
impz(b,a,50);
title('Impulse Response');
grid on;

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Step Response
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
figure;
if exist('stepz','file')
    stepz(b,a,75);
else
    [h,n] = impz(b,a,75);
    s = cumsum(h);
    stem(n,s,'filled');
    title('Step Response');
    xlabel('n (samples)');
    ylabel('Amplitude');
    grid on;
end

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Group Delay
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
figure;
grpdelay(b,a,1024);
title('Group Delay');
grid on;

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Objective 4 : Pole-Zero Plot
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
figure;
zplane(b,a);
title('Pole-Zero Plot');
grid on;