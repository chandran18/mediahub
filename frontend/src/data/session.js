import { createResource } from 'frappe-ui'
import { computed, reactive } from 'vue'

import { userResource } from './user'

export function sessionUser() {
  const cookies = new URLSearchParams(document.cookie.split('; ').join('&'))
  let _sessionUser = cookies.get('user_id')
  if (_sessionUser === 'Guest' || !_sessionUser) {
    _sessionUser = null
  }
  return _sessionUser ? decodeURIComponent(_sessionUser) : null
}

export const session = reactive({
  login: createResource({
    url: 'login',
    makeParams({ email, password }) {
      return { usr: email, pwd: password }
    },
    onSuccess(data) {
      userResource.reload()
      session.user = sessionUser()
      session.login.reset()
      window.location.href = data.default_route || '/dashboard'
    },
  }),
  logout: createResource({
    url: 'logout',
    onSuccess() {
      userResource.reset()
      session.user = sessionUser()
      window.location.href = '/'
    },
  }),
  user: sessionUser(),
  isLoggedIn: computed(() => !!session.user),
})
