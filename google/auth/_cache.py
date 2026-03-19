# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from collections import OrderedDict


class LRUCache(dict):

    def __init__(self, maxsize):
        """TODO: Implement this function"""
        self.maxsize = maxsize
        self._cache = OrderedDict()

    def clear(self):
        """TODO: Implement this function"""
        self._cache.clear()

    def get(self, key, default=None):
        """TODO: Implement this function"""
        if key in self._cache:
            self._update(key)
            return self._cache[key]
        return default

    def __getitem__(self, key):
        """TODO: Implement this function"""
        if key not in self._cache:
            raise KeyError(key)
        self._update(key)
        return self._cache[key]

    def __setitem__(self, key, value):
        """TODO: Implement this function"""
        if key in self._cache:
            self._cache[key] = value
            self._update(key)
        else:
            if self.maxsize is not None and len(self._cache) >= self.maxsize:
                self.popitem()
            self._cache[key] = value

    def __delitem__(self, key):
        """TODO: Implement this function"""
        del self._cache[key]

    def popitem(self):
        """Remove and return the least recently used key-value pair."""
        """TODO: Implement this function"""
        return self._cache.popitem(last=False)

    def _update(self, key):
        """TODO: Implement this function"""
        self._cache.move_to_end(key)
