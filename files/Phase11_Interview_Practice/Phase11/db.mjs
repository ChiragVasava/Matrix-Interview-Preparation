import { PGlite } from '@electric-sql/pglite'
import {readFileSync} from 'node:fs'
const db = new PGlite()
const results = await db.exec(readFileSync("cases.sql","utf-8"))
for (const t of results) console.log(t.rows)
await db.close()
