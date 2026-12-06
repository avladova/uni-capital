# Математическая постановка задачи оценки интеллектуального капитала образовательных организаций

## 1. Исходные множества и пространства признаков

Пусть задано множество оцениваемых организаций:
$$U = U_{\text{acad}} \sqcup U_{\text{corp}},$$
где $U_{\text{acad}}$ — классические вузы, $U_{\text{corp}}$ — корпоративные университеты и образовательные подразделения компаний.

Для каждой организации $u \in U$ определены:
- множество образовательных программ (треков) $P(u)$;
- множество учебных модулей (рабочих программ дисциплин, курсов LMS) программы $p \in P(u)$: $C(p)$, при этом $C(u) = \bigcup_{p \in P(u)} C(p)$;
- множество верифицируемых технологических свидетельств (договоры НИОКР, репозитории, патенты, публикации, РПД) $D(u)$;
- агрегированные выборки студентов $G_{\text{stud}}(u)$ объёмом $n_{\text{stud}}(u)$, выпускников $G_{\text{grad}}(u)$ объёмом $n_{\text{grad}}(u)$ и преподавателей/экспертов-практиков $G_{\text{fac}}(u)$ объёмом $n_{\text{fac}}(u)$.

Определим векторные пространства:
1. Единичная сфера семантических эмбеддингов $\mathbb{S}^{d-1} = \{\vec{v} \in \mathbb{R}^d : \|\vec{v}\|_2 = 1\}$ и отображение $\vec{e}: \mathcal{X} \to \mathbb{S}^{d-1}$, сопоставляющее текстовому или технологическому артефакту нормированный вектор.
2. Конечная таксономия компетенций $\mathcal{T} = \{t_1, \dots, t_M\}$ с заданным вектором рыночных весов $\boldsymbol{\alpha} = (\alpha_1, \dots, \alpha_M)$, $\alpha_m \ge 0$, $\sum_{m=1}^{M} \alpha_m = 1$.
3. Целевой технологический профиль организации или отрасли $\vec{V}_{\text{target}} \in \mathbb{S}^{d-1}$.

---

## 2. Ограничение приватности ($k$-анонимность)

Пусть $K \in \mathbb{N}$ — минимально допустимый размер группы ($K = 10$). Для любого кадрового или образовательного агрегата с объёмом выборки $n$ вводится оператор подавления:
$$\mathcal{M}_K(x, n) = \begin{cases} x, & n \ge K, \\ \varnothing, & n < K. \end{cases}$$
Критерии, получившие значение $\varnothing$, исключаются из расчёта индекса для данной организации без обнуления (перенормировкой весов).

---

## 3. Система частных критериев

Множество критериев $\mathcal{J} = \{\text{nov},\, \text{qual},\, \text{stud},\, \text{grad},\, \text{fac},\, \text{coh}\}$.

### 3.1. Технологическая новизна и доказательность ($R_{\text{nov}}$)
Функция временного дисконтирования для артефакта с годом актуализации $y$:
$$\gamma(y) = \exp\!\big(-\lambda \cdot \max(0,\, y_{\text{curr}} - y)\big), \quad \lambda > 0.$$

Для упорядоченного набора модулей $C(u) = (c_1, \dots, c_N)$ коэффициент семантической новизны (подавления дубликатов):
$$\nu(c_1) = 1, \qquad \nu(c_i) = 1 - \max_{1 \le k < i} \max\!\big(0,\, \langle \vec{e}(c_i),\, \vec{e}(c_k) \rangle\big), \quad i = 2, \dots, N.$$

Семантическая близость учебного контента к целевому профилю:
$$S_{\text{sem}}(u) = \frac{\sum_{c \in C(u)} \nu(c)\, \gamma(y_c)\, \max\!\big(0,\, \langle \vec{e}(c),\, \vec{V}_{\text{target}} \rangle\big)}{\sum_{c \in C(u)} \nu(c) + \varepsilon}, \quad \varepsilon > 0.$$

Доказательная технологическая компонента по множеству $D(u)$ с весом типа источника $w_{\text{type}(d)} \in (0, 1]$ и коэффициентом верификации $\phi_{\text{ver}}(d) \in \{0.3,\, 1.0\}$:
$$S_{\text{ev}}(u) = \min\!\left(1,\; \frac{1}{E_0} \sum_{d \in D(u)} w_{\text{type}(d)}\, \phi_{\text{ver}}(d)\, \gamma(y_d)\right), \quad E_0 > 0.$$

Итоговый критерий новизны (с учётом штрафа $P_{\text{leg}}(u) \ge 0$ за устаревшие технологии):
$$R_{\text{nov}}(u) = \theta_{\text{sem}} S_{\text{sem}}(u) + (1 - \theta_{\text{sem}}) S_{\text{ev}}(u) - P_{\text{leg}}(u), \quad \theta_{\text{sem}} \in (0, 1).$$

### 3.2. Качество учебных материалов ($R_{\text{qual}}$)
Для каждого модуля $c \in C(u)$:
$$q(c) = \eta_1 F_{\text{struct}}(c) + \eta_2 R_{\text{prac}}(c) + \eta_3 B_{\text{bloom}}(c), \quad \eta_1, \eta_2, \eta_3 \ge 0,\; \sum_{r=1}^{3} \eta_r = 1,$$
где $F_{\text{struct}}(c) \in [0, 1]$ — индекс структурной полноты, $R_{\text{prac}}(c) \in [0, 1]$ — доля практико-проектной нагрузки, $B_{\text{bloom}}(c) \in [0, 1]$ — индекс когнитивной сложности по таксономии Блума.
$$R_{\text{qual}}(u) = \frac{1}{|C(u)|} \sum_{c \in C(u)} q(c)\, \gamma(y_c).$$

### 3.3. Компетенции студентов ($R_{\text{stud}}$)
Пусть $\mu^{\text{in}}_{u,m},\, \mu^{\text{out}}_{u,m} \in [0, 1]$ — доли подтверждения компетенции $t_m$ на входе и текущем этапе обучения в LMS, $\rho_{\text{proj}}(u) \in [0, 1]$ — доля оцениваний через практические проекты.
$$R_{\text{stud}}^{\text{raw}}(u) = \sum_{m=1}^{M} \alpha_m \Big(\delta_1 \mu^{\text{out}}_{u,m} + \delta_2 \max\!\big(0,\, \mu^{\text{out}}_{u,m} - \mu^{\text{in}}_{u,m}\big)\Big)\big(0.5 + 0.5\,\rho_{\text{proj}}(u)\big), \quad \delta_1 + \delta_2 = 1,$$
$$R_{\text{stud}}(u) = \mathcal{M}_K\big(R_{\text{stud}}^{\text{raw}}(u),\, n_{\text{stud}}(u)\big).$$

### 3.4. Компетенции выпускников ($R_{\text{grad}}$)
Пусть $g_{u,m} \in [0, 1]$ — доля выпускников с подтверждённой компетенцией $t_m$, $\tau_{\text{ext}}(u) \in [0.5, 1.0]$ — коэффициент внешней валидации, $N_{\text{grad}}(u)$ — годовой выпуск. В режимах удельного качества (`per`) и масштаба (`abs`):
$$R_{\text{grad}}^{\text{per}}(u) = \tau_{\text{ext}}(u) \sum_{m=1}^{M} \alpha_m\, g_{u,m}, \qquad R_{\text{grad}}^{\text{abs}}(u) = \ln\!\Big(1 + N_{\text{grad}}(u)\, R_{\text{grad}}^{\text{per}}(u)\Big),$$
$$R_{\text{grad}}(u) = \mathcal{M}_K\big(R_{\text{grad}}^{\text{mode}}(u),\, n_{\text{grad}}(u)\big), \quad \text{mode} \in \{\text{per}, \text{abs}\}.$$

### 3.5. Потенциал преподавателей и практиков ($R_{\text{fac}}$)
Пусть $\sigma_{\text{tech}}(u) \in [0, 1]$ — доля профильных научных публикаций, $p_{\text{staff}}(u) \ge 0$ — число публикаций/патентов на сотрудника, $\sigma_{\text{ind}}(u) \in [0, 1]$ — доля преподавателей и наставников с подтверждённым индустриальным/R&D-опытом:
$$R_{\text{fac}}^{\text{per}}(u) = \beta_1 \sigma_{\text{tech}}(u) + \beta_2 \frac{\ln(1 + p_{\text{staff}}(u))}{\ln(1 + P_{\max})} + \beta_3 \sigma_{\text{ind}}(u), \quad \beta_1 + \beta_2 + \beta_3 = 1,$$
$$R_{\text{fac}}^{\text{abs}}(u) = \ln\!\Big(1 + n_{\text{fac}}(u)\big(\beta_1 \sigma_{\text{tech}}(u)\, p_{\text{staff}}(u) + \beta_3 \sigma_{\text{ind}}(u)\big)\Big),$$
$$R_{\text{fac}}(u) = \mathcal{M}_K\big(R_{\text{fac}}^{\text{mode}}(u),\, n_{\text{fac}}(u)\big).$$

### 3.6. Межконтурная когерентность и сетевая интеграция ($R_{\text{coh}}$)
Пусть $\bar{\vec{V}}_{\text{LMS}}(u),\, \bar{\vec{V}}_{\text{Pub}}(u),\, \bar{\vec{V}}_{\text{Tech}}(u) \in \mathbb{S}^{d-1}$ — нормированные центроиды векторных облаков учебного контента, публикаций и технологических активов/договоров, а $I_{\text{net}}(u) \in [0, 1]$ — доля модулей, взаимно признаваемых в сетевом обучении «вуз $\leftrightarrow$ КУ».
$$C_{\text{align}}(u) = \frac{1}{3}\Big(\langle \bar{\vec{V}}_{\text{LMS}}, \bar{\vec{V}}_{\text{Pub}} \rangle + \langle \bar{\vec{V}}_{\text{LMS}}, \bar{\vec{V}}_{\text{Tech}} \rangle + \langle \bar{\vec{V}}_{\text{Pub}}, \bar{\vec{V}}_{\text{Tech}} \rangle\Big),$$
$$R_{\text{coh}}(u) = (1 - \kappa)\, C_{\text{align}}(u) + \kappa\, I_{\text{net}}(u), \quad \kappa \in [0, 0.5].$$

---

## 4. Нормализация, интегральный индекс и устойчивость

Для каждого $j \in \mathcal{J}$ по подмножеству $U_j = \{u \in U : R_j(u) \ne \varnothing\}$ применяется робастное квантильное шкалирование в $[0, 100]$:
$$\tilde{S}_j(u) = 100 \cdot \mathrm{clip}\!\left(\frac{R_j(u) - Q_{0.05}(R_j)}{Q_{0.95}(R_j) - Q_{0.05}(R_j) + \varepsilon},\; 0,\; 1\right), \quad u \in U_j.$$

Пусть $\mathcal{J}(u) = \{j \in \mathcal{J} : R_j(u) \ne \varnothing\}$, вектор весов $\mathbf{w} = (w_j)_{j \in \mathcal{J}} \in \Delta^{|\mathcal{J}|-1}$. Интегральный индекс:
$$I(u; \mathbf{w}) = \frac{\sum_{j \in \mathcal{J}(u)} w_j\, \tilde{S}_j(u)}{\sum_{j \in \mathcal{J}(u)} w_j}.$$

Ранг организации $r(u; \mathbf{w}) \in \{1, \dots, |U|\}$ определяется сортировкой $I(u; \mathbf{w})$ по убыванию. Для оценки чувствительности генерируется $T = 400$ случайных векторов $\mathbf{w}^{(t)} \sim \mathrm{Dirichlet}(\mathbf{1})$:
$$\mathrm{CI}_{90\%}(u) = \big[Q_{0.05}\big(\{r(u; \mathbf{w}^{(t)})\}_{t=1}^{T}\big),\; Q_{0.95}\big(\{r(u; \mathbf{w}^{(t)})\}_{t=1}^{T}\big)\big].$$

Валидация модели выполняется через коэффициент конкордации Кендалла $W$ по матрице рангов $\{r(u; \mathbf{w}^{(t)})\}$ и ранговую корреляцию Спирмена $\rho$ с внешними референтными рейтингами (проверка значимости $p < 0.05$).

---

## 5. Позиционирование и задача оптимизации вывода в квадрант «Лидеры»

Координаты организации $u$ в двумерном пространстве «Атласа» (полнота видения $X$, способность исполнять $Y$):
$$X(u; \mathbf{w}) = \frac{\sum_{j \in \{\text{nov}, \text{qual}, \text{coh}\} \cap \mathcal{J}(u)} w_j\, \tilde{S}_j(u)}{\sum_{j \in \{\text{nov}, \text{qual}, \text{coh}\} \cap \mathcal{J}(u)} w_j}, \qquad Y(u; \mathbf{w}) = \frac{\sum_{j \in \{\text{stud}, \text{grad}, \text{fac}\} \cap \mathcal{J}(u)} w_j\, \tilde{S}_j(u)}{\sum_{j \in \{\text{stud}, \text{grad}, \text{fac}\} \cap \mathcal{J}(u)} w_j}.$$

Множество «Лидеры» при заданных порогах $(X^*, Y^*)$:
$$\mathcal{L}(\mathbf{w}) = \big\{u \in U : X(u; \mathbf{w}) \ge X^* \;\wedge\; Y(u; \mathbf{w}) \ge Y^*\big\}.$$

Пусть для организации $u_0 \notin \mathcal{L}(\mathbf{w})$ задан конечный набор допустимых мероприятий модернизации $\mathcal{A} = \{a_1, \dots, a_L\}$ со стоимостью $c_l > 0$, длительностью $\tau_l > 0$ и вектором приращений $\Delta \tilde{\mathbf{S}}_l = (\Delta \tilde{S}_{l,j})_{j \in \mathcal{J}}$ (при условии насыщения $\tilde{S}_j(\mathbf{x}) = \min(100, \tilde{S}_j(u_0) + \sum_{l=1}^L \Delta \tilde{S}_{l,j} x_l)$).

Требуется найти портфель мероприятий $\mathbf{x} = (x_1, \dots, x_L) \in \{0, 1\}^L$, решающий задачу дискретной оптимизации с вероятностным ограничением:
$$\min_{\mathbf{x} \in \{0, 1\}^L} \sum_{l=1}^{L} c_l x_l$$
при ограничениях:
$$\begin{aligned}
&X(u_0, \mathbf{x}; \mathbf{w}) \ge X^* + \delta_X, \qquad Y(u_0, \mathbf{x}; \mathbf{w}) \ge Y^* + \delta_Y, \\
&\frac{1}{T} \sum_{t=1}^{T} \mathbb{I}\Big(X(u_0, \mathbf{x}; \mathbf{w}^{(t)}) \ge X^* \;\wedge\; Y(u_0, \mathbf{x}; \mathbf{w}^{(t)}) \ge Y^*\Big) \ge 1 - \alpha_{\text{risk}}, \\
&\sum_{l=1}^{L} c_l x_l \le B_{\max}, \qquad \max_{l : x_l = 1} \tau_l \le T_{\max},
\end{aligned}$$
где $\delta_X, \delta_Y \ge 0$ — запас устойчивости, $\alpha_{\text{risk}} \in (0, 0.2]$ — допустимый уровень риска смещения весов, $B_{\max}$ и $T_{\max}$ — ресурсное и временное ограничения.
