SELECT COUNT(aluno_id) AS total_de_alunos FROM alunos;

SELECT nome_curso FROM cursos WHERE departamento = 'Tecnologia';

SELECT c.nome_curso, COUNT(m.aluno_id_fk) AS quantidade_de_alunos
FROM matriculas m
    JOIN cursos c ON m.curso_id_fk = c.curso_id
GROUP BY
    c.nome_curso
ORDER BY quantidade_de_alunos DESC;

SELECT nome_completo, data_nascimento
FROM alunos
ORDER BY data_nascimento ASC
LIMIT 1;

SELECT a.nome_completo, c.nome_curso, m.data_matricula
FROM
    matriculas m
    JOIN alunos a ON m.aluno_id_fk = a.aluno_id
    JOIN cursos c ON m.curso_id_fk = c.curso_id
WHERE
    STRFTIME ('%Y', m.data_matricula) = '2024';