\#~/Documents/dist\_sys\_NIS\_HW1/shopping\_app


Генерация отчёта в allure

pytest --alluredir=allure-results

\#allure generate --clean -o allure-report allure-results

\#allure open allure-report

\#pytest --cov=shopping\_app --cov-report=term-missing

