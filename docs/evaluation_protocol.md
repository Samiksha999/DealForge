
# Evaluation Protocol

## 1. Purpose

This document defines the evaluation procedure used to assess AI agent performance in DealForge.

## 2. Evaluation Workflow

Each benchmark task follows the same evaluation workflow:

1. Load the task.
2. Provide task instructions to the agent.
3. Capture the agent response.
4. Compare the response with reference criteria.
5. Record the evaluation outcome.

## 3. Evaluation Metrics

### Task Success Rate

Percentage of tasks successfully completed.

### Accuracy

Proportion of correctly completed evaluation criteria.

### Failure Rate

Percentage of tasks where the agent fails to meet the required criteria.

### Consistency

Measures whether the agent produces reliable outcomes across comparable tasks.

### Tool-Use Reliability

Measures whether the agent uses available tools appropriately.

## 4. Evaluation Conditions

- Use identical task inputs when comparing agents.
- Maintain consistent evaluation criteria.
- Record failed and incomplete executions.
- Avoid modifying reference labels during evaluation.

## 5. Reporting

Evaluation reports should include:

- Total tasks evaluated
- Successful tasks
- Failed tasks
- Success rate
- Accuracy
- Observed failure patterns

## 6. Reproducibility

Record model configurations, evaluation settings, benchmark versions, and experiment outputs.

## 7. Interpretation

Metrics should be considered together rather than treating a single metric as a complete measure of agent reliability.
