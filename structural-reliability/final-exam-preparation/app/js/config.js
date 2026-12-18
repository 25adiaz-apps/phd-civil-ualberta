// App configuration
export const CONFIG = {
  appName: 'Structural Reliability · Final',
  examDate: '2026-12-18T13:00:00-07:00',
  dataOwner: '25adiaz-apps',
  dataRepo: 'structural-reliability-exam-data',
  dataBranch: 'main',
  version: '1.0.0'
};

export const MODULES = [
  { id: 'M0', file: 'M00', title: 'El mapa del curso', priority: 3 },
  { id: 'M1', file: 'M01', title: 'Eventos y probabilidad', priority: 2 },
  { id: 'M2', file: 'M02', title: 'Variables aleatorias y distribuciones', priority: 2 },
  { id: 'M3', file: 'M03', title: 'Funciones de VA y vectores aleatorios', priority: 2 },
  { id: 'M4', file: 'M04', title: 'Fundamentos de confiabilidad', priority: 3 },
  { id: 'M5', file: 'M05', title: 'Factores de seguridad y formatos de diseño', priority: 2 },
  { id: 'M6', file: 'M06', title: 'FOSM, MVFOSM y Hasofer–Lind', priority: 3 },
  { id: 'M7', file: 'M07', title: 'FORM y SORM', priority: 3 },
  { id: 'M8', file: 'M08', title: 'Simulación: generar muestras', priority: 2 },
  { id: 'M9', file: 'M09', title: 'Monte Carlo para confiabilidad', priority: 3 },
  { id: 'M10', file: 'M10', title: 'Reducción de varianza y métodos avanzados', priority: 2 },
  { id: 'M11', file: 'M11', title: 'Inferencia estadística y Bayes', priority: 2 },
  { id: 'M12', file: 'M12', title: 'Riesgo, normas y confiabilidad objetivo', priority: 3 }
];

export const ARCHETYPES = {
  A1: 'Contexto decorativo, concepto simple',
  A2: 'Concepto erróneo dicho en clase',
  A3: 'Reconocer la distribución en una fórmula',
  A4: 'Álgebra de eventos con lenguaje preciso',
  A5: 'Derivación corta desde la definición',
  A6: 'Elegir el camino simple',
  A7: 'Palabra clave que cambia el método',
  A8: 'Problema encadenado',
  A9: 'Comparar métodos / cuándo aplica',
  A10: 'Interpretación numérica rápida',
  A11: 'Pregunta anunciada',
  A12: 'Pregunta que hicieron los estudiantes'
};
