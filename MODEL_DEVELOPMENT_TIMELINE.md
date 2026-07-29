# Model Development Timeline

This file follows the numbered experiment stages in
`Wang_Yicheng_2502677D_MLDP_Project.ipynb`.

## View the Timeline in VS Code

1. Open `Wang_Yicheng_2502677D_MLDP_Project.ipynb` in VS Code.
2. Open the Explorer panel.
3. Expand **Timeline** near the bottom of the Explorer.
4. Select each commit to see the notebook progress from baseline to final model.

## Planned Experiment Order

1. Establish a median no-learning baseline.
2. Try Linear Regression using the taught fit-predict-evaluate pattern.
3. Try a Decision Tree and inspect overfitting.
4. Try Random Forest.
5. Try Gradient Boosting.
6. Compare every candidate quantitatively and qualitatively.
7. Test domain feature engineering while holding the model and rows fixed.
8. Tune the selected model using RandomizedSearchCV.
9. Evaluate the fixed final model once on the untouched test set.

The executed notebook will replace this planned list with the measured results and
decisions after every stage.
