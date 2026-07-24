clc;
clear;
close all;

% Filter Specifications
Fs = 10000;
Fp = 1000;
Fst = 1500;
Rp = 1;
Rs = 60;

% Normalize Frequencies
Wp = Fp/(Fs/2);
Ws = Fst/(Fs/2);

% Determine Filter Order
[N,Wn] = buttord(Wp,Ws,Rp,Rs);

% Design Butterworth Low-Pass Filter
[b,a] = butter(N,Wn,'low');

% Display Results
fprintf('Minimum Filter Order (N) = %d\n',N);
fprintf('Cutoff Frequency (Wn) = %.4f\n',Wn);

%% Objective 2
figure;
freqz(b,a);

%% Objective 3 - Impulse Response
figure;
impz(b,a,50);

%% Step Response
figure;
stepz(b,a);

%% Objective 4 - Pole Zero Plot
figure;
zplane(b,a);