import path from "node:path"
import vue from "@vitejs/plugin-vue"
import frappeui from "frappe-ui/vite"
import { defineConfig } from "vite"

// This app has no single SPA shell: every page is a Frappe www/ page whose
// body mounts one of these entries as a Vue island (see
// mediahub_ai/utils/pages.py::render_app_page, which reads this build's
// manifest.json to inject the right <script>/<link> tags per route). So we
// skip frappeui's buildConfig/jinjaBootData (both assume one index.html) and
// build multiple JS entry points instead.
const entries = {
	home: path.resolve(__dirname, "src/entries/home.js"),
	seo: path.resolve(__dirname, "src/entries/seo.js"),
	pricing: path.resolve(__dirname, "src/entries/pricing.js"),
	auth: path.resolve(__dirname, "src/entries/auth.js"),
	dashboard: path.resolve(__dirname, "src/entries/dashboard.js"),
}

// https://vitejs.dev/config/
export default defineConfig({
	base: "/assets/mediahub_ai/frontend/",
	plugins: [
		frappeui({
			frappeProxy: true,
			jinjaBootData: false,
			lucideIcons: true,
			buildConfig: false,
		}),
		vue(),
	],
	build: {
		chunkSizeWarningLimit: 1500,
		outDir: "../mediahub_ai/public/frontend",
		emptyOutDir: true,
		target: "es2015",
		sourcemap: true,
		manifest: true,
		rollupOptions: {
			input: entries,
		},
	},
	resolve: {
		alias: {
			"@": path.resolve(__dirname, "src"),
			"tailwind.config.js": path.resolve(__dirname, "tailwind.config.js"),
		},
	},
	optimizeDeps: {
		include: ["feather-icons", "showdown", "highlight.js/lib/core", "interactjs"],
		entries: Object.values(entries),
	},
	server: {
		allowedHosts: true,
	},
})
