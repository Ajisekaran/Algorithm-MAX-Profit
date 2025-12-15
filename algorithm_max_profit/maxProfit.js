
function calculateMaxProfit(totalTime) {
    const properties = [
        { type: "T", buildTime: 5, earningPerUnit: 1500 },
        { type: "P", buildTime: 4, earningPerUnit: 1000 },
        { type: "C", buildTime: 10, earningPerUnit: 2000 }
    ];

    let bestEarnings = 0;
    let bestCombination = { T: 0, P: 0, C: 0 };

    
    function dfs(timeUsed, currentEarnings, counts) {
        if (currentEarnings > bestEarnings) {
            bestEarnings = currentEarnings;
            bestCombination = { ...counts };
        }

        for (const prop of properties) {
            if (timeUsed + prop.buildTime <= totalTime) {
                const remainingTime = totalTime - (timeUsed + prop.buildTime);
                const profit = remainingTime * prop.earningPerUnit;

                counts[prop.type]++;
                dfs(
                    timeUsed + prop.buildTime,
                    currentEarnings + profit,
                    counts
                );
                counts[prop.type]--;
            }
        }
    }

    dfs(0, 0, { T: 0, P: 0, C: 0 });

    return {
        T: bestCombination.T,
        P: bestCombination.P,
        C: bestCombination.C,
        earnings: bestEarnings
    };
}



function runTest(timeUnit) {
    const result = calculateMaxProfit(timeUnit);
    console.log(`Time Unit: ${timeUnit}`);
    console.log(
        `T: ${result.T} P: ${result.P} C: ${result.C}`
    );
    console.log(`Earnings: $${result.earnings}`);
    console.log("----------------------------");
}


runTest(7);
runTest(8);
runTest(13);


