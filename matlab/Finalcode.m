%% RF Network Performance and Antenna Diversity Analysis
% Analysis of LTE measurement data across seven
% antenna diversity configurations.

clear;
close all;
clc;

%% Load measurement data

scriptDirectory = fileparts(mfilename('fullpath'));

dataDirectory = fullfile( ...
    scriptDirectory, '..', 'data', 'excel');

data_1a = readmatrix(fullfile(dataDirectory, ...
    'measurement_data_case_1a.xlsx'));

data_1b = readmatrix(fullfile(dataDirectory, ...
    'measurement_data_case_1b.xlsx'));

data_1c = readmatrix(fullfile(dataDirectory, ...
    'measurement_data_case_1c.xlsx'));

data_1d = readmatrix(fullfile(dataDirectory, ...
    'measurement_data_case_1d.xlsx'));

data_2a = readmatrix(fullfile(dataDirectory, ...
    'measurement_data_case_2a.xlsx'));

data_2b = readmatrix(fullfile(dataDirectory, ...
    'measurement_data_case_2b.xlsx'));

data_2c = readmatrix(fullfile(dataDirectory, ...
    'measurement_data_case_2c.xlsx'));

%% Extract uplink throughput
% Column 6: PUSCH throughput

throughput_1a = data_1a(:, 6);
throughput_1b = data_1b(:, 6);
throughput_1c = data_1c(:, 6);
throughput_1d = data_1d(:, 6);

throughput_2a = data_2a(:, 6);
throughput_2b = data_2b(:, 6);
throughput_2c = data_2c(:, 6);

%% Calculate empirical CDFs

[f_1a, x_1a] = ecdf(throughput_1a);
[f_1b, x_1b] = ecdf(throughput_1b);
[f_1c, x_1c] = ecdf(throughput_1c);
[f_1d, x_1d] = ecdf(throughput_1d);

[f_2a, x_2a] = ecdf(throughput_2a);
[f_2b, x_2b] = ecdf(throughput_2b);
[f_2c, x_2c] = ecdf(throughput_2c);

%% Space diversity CDF

figure;

plot(x_1a, f_1a, 'LineWidth', 2);
hold on;

plot(x_1b, f_1b, 'LineWidth', 2);
plot(x_1c, f_1c, 'LineWidth', 2);
plot(x_1d, f_1d, 'LineWidth', 2);

title('Empirical CDF of Uplink Throughput: 1a-1d');
xlabel('Throughput (Mbps)');
ylabel('F(x)');

legend('1a', '1b', '1c', '1d', ...
    'Location', 'best');

grid on;
hold off;

%% Polarization diversity CDF

figure;

plot(x_2a, f_2a, 'LineWidth', 2);
hold on;

plot(x_2b, f_2b, 'LineWidth', 2);
plot(x_2c, f_2c, 'LineWidth', 2);

title('Empirical CDF of Uplink Throughput: 2a-2c');
xlabel('Throughput (Mbps)');
ylabel('F(x)');

legend('2a', '2b', '2c', ...
    'Location', 'best');

grid on;
hold off;

%% Calculate mean throughput

files = {
    'measurement_data_case_1a.xlsx',
    'measurement_data_case_1b.xlsx',
    'measurement_data_case_1c.xlsx',
    'measurement_data_case_1d.xlsx',
    'measurement_data_case_2a.xlsx',
    'measurement_data_case_2b.xlsx',
    'measurement_data_case_2c.xlsx'
};

mean_downlink = zeros(1, length(files));
mean_uplink = zeros(1, length(files));

for i = 1:length(files)

    data = readmatrix( ...
        fullfile(dataDirectory, files{i}));

    % Column 5: PDSCH downlink throughput
    mean_downlink(i) = mean( ...
        data(:, 5), 'omitnan');

    % Column 6: PUSCH uplink throughput
    mean_uplink(i) = mean( ...
        data(:, 6), 'omitnan');

end

%% Define visualization colors

light_green = [0.6 0.9 0.6];
light_blue = [0.6 0.9 1];

caseLabels = {
    '1a', '1b', '1c', '1d', ...
    '2a', '2b', '2c'
};

%% Mean downlink throughput

figure;

bar(mean_downlink, ...
    'FaceColor', light_blue, ...
    'EdgeColor', 'none');

title('Mean Downlink Throughput (PDSCHThrptPCell)');
xlabel('Case');
ylabel('Throughput (Mbps)');

set(gca, ...
    'XTickLabel', caseLabels, ...
    'XTick', 1:length(files));

grid on;

%% Mean uplink throughput

figure;

bar(mean_uplink, ...
    'FaceColor', light_green, ...
    'EdgeColor', 'none');

title('Mean Uplink Throughput (PUSCHThrptPCell)');
xlabel('Case');
ylabel('Throughput (Mbps)');

set(gca, ...
    'XTickLabel', caseLabels, ...
    'XTick', 1:length(files));

grid on;

%% Display numerical results

results = table( ...
    caseLabels', ...
    mean_downlink', ...
    mean_uplink', ...
    'VariableNames', ...
    {'Case', 'MeanDownlink', 'MeanUplink'});

disp(results);
