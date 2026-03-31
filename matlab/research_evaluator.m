function research_evaluator()
    % RESEARCH_EVALUATOR - Coherence analysis of betting markets    
    URL = 'https://www.football-data.co.uk/mmz4281/2425/I1.csv';
    data = readtable(webread(URL), 'VariableNamingRule', 'preserve');
    
    % Axiom: p_i = 1/q_i. The sum must be 1 for coherence.
    % Normalized Matrix for B365
    Q = [data.B365H, data.B365D, data.B365A];
    P_raw = 1 ./ Q;
    P_coherent = P_raw ./ sum(P_raw, 2);
    
    % Outcome Matrix (One-Hot Encoding)
    O = zeros(size(P_coherent));
    O(strcmp(data.FTR, 'H'), 1) = 1;
    O(strcmp(data.FTR, 'D'), 2) = 1;
    O(strcmp(data.FTR, 'A'), 3) = 1;
    
    % Quadratic Score (Brier) Calculation
    BS = sum((P_coherent - O).^2, 2);
    
    % Visualization of Convergence
    figure;
    plot(cumsum(BS) ./ (1:length(BS))');
    title('Asymptotic Convergence of Mean Brier Score');
    xlabel('Sample Size (Matches)'); ylabel('E[BS]');
    grid on;
end