const express = require('express');
const { Pool } = require('pg');
const cors = require('cors');
const path = require('path');
require('dotenv').config();

const app = express();
app.use(cors());
app.use(express.json());

// Serve static files from current directory
app.use(express.static(path.join(__dirname)));

app.get('/', (req, res) => {
  res.sendFile(path.join(__dirname, 'index.html'));
});

const pool = new Pool({
  connectionString: process.env.DATABASE_URL,
  ssl: { rejectUnauthorized: false }
});

// Criar tabela se não existir
pool.query(`
  CREATE TABLE IF NOT EXISTS convites (
    id SERIAL PRIMARY KEY,
    nome TEXT NOT NULL,
    escolha TEXT NOT NULL,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(nome)
  );
`).catch(err => console.error('Erro ao criar tabela:', err));

// Rota para salvar escolha
app.post('/save', async (req, res) => {
  const { nome, escolha } = req.body;
  if (!nome || !escolha || !['sim', 'nao'].includes(escolha)) {
    return res.status(400).json({ error: 'Nome e escolha (sim/nao) obrigatórios' });
  }
  try {
    await pool.query(
      'INSERT INTO convites (nome, escolha) VALUES ($1, $2) ON CONFLICT (nome) DO UPDATE SET escolha = EXCLUDED.escolha, timestamp = CURRENT_TIMESTAMP',
      [nome, escolha]
    );
    res.json({ ok: true });
  } catch (err) {
    console.error(err);
    res.status(500).json({ error: 'Erro ao salvar' });
  }
});

// Rota para obter escolha de um convidado
app.get('/choice', async (req, res) => {
  const { nome } = req.query;
  if (!nome) {
    return res.status(400).json({ error: 'Nome obrigatório' });
  }
  try {
    const result = await pool.query('SELECT escolha FROM convites WHERE nome = $1', [nome]);
    if (result.rows.length > 0) {
      res.json({ escolha: result.rows[0].escolha });
    } else {
      res.json({ escolha: null });
    }
  } catch (err) {
    console.error(err);
    res.status(500).json({ error: 'Erro ao buscar' });
  }
});

// Rota para obter todas as escolhas
app.get('/choices', async (req, res) => {
  try {
    const result = await pool.query('SELECT nome, escolha FROM convites ORDER BY nome');
    const choices = {};
    result.rows.forEach(row => {
      choices[row.nome] = { choice: row.escolha };
    });
    res.json(choices);
  } catch (err) {
    console.error(err);
    res.status(500).json({ error: 'Erro ao buscar todas as escolhas' });
  }
});

// Rota para resetar escolha de um convidado
app.post('/reset', async (req, res) => {
  const { nome } = req.body;
  if (!nome) {
    return res.status(400).json({ error: 'Nome obrigatório' });
  }
  try {
    await pool.query('DELETE FROM convites WHERE nome = $1', [nome]);
    res.json({ ok: true });
  } catch (err) {
    console.error(err);
    res.status(500).json({ error: 'Erro ao resetar' });
  }
});

// Rota para resetar todas as escolhas
app.post('/resetall', async (req, res) => {
  try {
    await pool.query('DELETE FROM convites');
    res.json({ ok: true });
  } catch (err) {
    console.error(err);
    res.status(500).json({ error: 'Erro ao resetar todas' });
  }
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Servidor rodando na porta ${PORT}`);
});
