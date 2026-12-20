// App configuration
export const CONFIG = {
  appName: 'Machine Learning · Final',
  examDate: '2026-12-22T17:30:00-07:00',
  dataOwner: '25adiaz-apps',
  dataRepo: 'machine-learning-exam-data',
  dataBranch: 'main',
  version: '1.0.0'
};

export const MODULES = [
  { id: 'M0', file: 'M00', title: 'Mapa del curso y estrategia', priority: 3 },
  { id: 'M1', file: 'M01', title: 'Regresión lineal y descenso de gradiente', priority: 3 },
  { id: 'M2', file: 'M02', title: 'Regresión logística y multiclase', priority: 3 },
  { id: 'M3', file: 'M03', title: 'Sobreajuste y regularización', priority: 3 },
  { id: 'M4', file: 'M04', title: 'Selección de modelos, sesgo/varianza y métricas', priority: 3 },
  { id: 'M5', file: 'M05', title: 'SVM y kernels', priority: 3 },
  { id: 'M6', file: 'M06', title: 'Redes neuronales', priority: 3 },
  { id: 'M7', file: 'M07', title: 'Deep learning y CNN', priority: 3 },
  { id: 'M8', file: 'M08', title: 'Clustering: k-means', priority: 3 },
  { id: 'M9', file: 'M09', title: 'PCA', priority: 3 },
  { id: 'M10', file: 'M10', title: 'Aprendizaje por refuerzo y Q-learning', priority: 3 },
  { id: 'M11', file: 'M11', title: 'LLMs y agentes', priority: 1 }
];

// Mental operation of an item (PLAN §11.2, axis O). Stored in item.archetype.
export const ARCHETYPES = {
  O1: 'Recordar o definir',
  O2: 'Aplicar hacia adelante',
  O3: 'Problema inverso',
  O4: 'Leer una representación (figura, tabla, código)',
  O5: 'Diagnosticar',
  O6: 'Predecir el efecto de un cambio',
  O7: 'Comparar o elegir método',
  O8: 'Encontrar el error',
  O9: 'Caso extremo',
  O10: 'Ordenar o completar pasos',
  O11: 'Contar dimensiones o parámetros',
  O12: 'Conectar dos temas',
  O13: 'Transferir a ingeniería civil'
};

// Format of an item (PLAN §11.2, axis F). Stored in item.format.
export const FORMATS = {
  F1: 'Selección simple',
  F2: 'Check all that apply',
  F3: 'V/F + por qué',
  F4: 'Numérico a mano',
  F5: 'Elegir la figura',
  F6: 'Diagnóstico con justificación',
  F7: 'Ítem NOT/FALSE',
  F8: 'Completar u ordenar'
};
