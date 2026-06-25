const fs = require('node:fs');
const path = require('node:path');
const { createClient } = require('@libsql/client');

const projectRoot = path.resolve(__dirname, '..');
const configDir = path.join(projectRoot, '.promptfoo');

function readEvalId() {
  const argIndex = process.argv.findIndex((arg) => arg === '--eval-id' || arg === '-e');
  if (argIndex >= 0 && process.argv[argIndex + 1]) {
    return process.argv[argIndex + 1];
  }
  if (process.argv[2] && !process.argv[2].startsWith('-')) {
    return process.argv[2];
  }

  const lastWrittenPath = path.join(configDir, 'evalLastWritten');
  const raw = fs.readFileSync(lastWrittenPath, 'utf8').trim();
  const marker = ':20';
  const markerIndex = raw.lastIndexOf(marker);
  return markerIndex >= 0 ? raw.slice(0, markerIndex) : raw;
}

function parseJson(value) {
  if (!value) {
    return undefined;
  }
  try {
    return typeof value === 'string' ? JSON.parse(value) : value;
  } catch {
    return value;
  }
}

function shorten(value, max = 900) {
  if (value == null || value === '') {
    return '';
  }
  const text = typeof value === 'string' ? value : JSON.stringify(value, null, 2);
  return text.length > max ? `${text.slice(0, max)}...` : text;
}

function failureKind(value) {
  const code = Number(value);
  if (code === 1) {
    return 'assertion failed';
  }
  if (code === 2) {
    return 'provider/grader error';
  }
  return `code ${value}`;
}

async function main() {
  const evalId = readEvalId();
  const dbPath = `file:///${path.join(configDir, 'promptfoo.db').replace(/\\/g, '/')}`;
  const client = createClient({ url: dbPath });

  const evalRows = await client.execute({
    sql: 'select id, description, created_at from evals where id = ?',
    args: [evalId],
  });

  if (evalRows.rows.length === 0) {
    throw new Error(`Eval not found: ${evalId}`);
  }

  const rows = await client.execute({
    sql: `select test_idx, prompt_idx, success, failure_reason, error, test_case, response, grading_result
          from eval_results
          where eval_id = ?
          order by test_idx, prompt_idx`,
    args: [evalId],
  });

  const failures = rows.rows.filter((row) => Number(row.success) !== 1 || row.error);
  console.log(`Eval: ${evalId}`);
  console.log(`Results: ${rows.rows.length - failures.length}/${rows.rows.length} passed`);

  if (failures.length === 0) {
    console.log('No failures or errors.');
    await client.close();
    return;
  }

  for (const row of failures) {
    const testCase = parseJson(row.test_case);
    const response = parseJson(row.response);
    const grading = parseJson(row.grading_result);
    const components = Array.isArray(grading?.componentResults) ? grading.componentResults : [];

    console.log('\n--- Failure ---');
    console.log(`test_idx: ${row.test_idx}`);
    console.log(`prompt_idx: ${row.prompt_idx}`);
    console.log(`kind: ${failureKind(row.failure_reason)}`);
    console.log(`task: ${testCase?.vars?.task || shorten(testCase, 300)}`);

    if (row.error) {
      console.log('\nerror:');
      console.log(shorten(row.error, 1400));
    }

    const output = response?.output ?? response;
    if (output) {
      console.log('\nmodel output:');
      console.log(shorten(output, 1400));
    }

    if (components.length > 0) {
      console.log('\nassertions:');
      for (const component of components) {
        const type = component.assertion?.type || 'unknown';
        const status = component.pass ? 'PASS' : 'FAIL';
        console.log(`- ${status} ${type}: ${shorten(component.reason, 500)}`);
      }
    } else if (grading?.reason) {
      console.log('\ngrading reason:');
      console.log(shorten(grading.reason, 1000));
    }
  }

  await client.close();
}

main().catch((error) => {
  console.error(error.message || error);
  process.exit(1);
});
