.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

===============================
Website Slides Maintenance Mode
===============================

* Puts the eLearning pages in maintenance mode: visitors see the maintenance
  message instead of the course list, course pages, lessons and course
  invitation and share links. Without a message, a default text is shown.
* Website designers still see the pages normally.

Installation
============
\-

Configuration
=============
* Uses the same switch and message as
  ``website_sale_maintenance_mode``: go to Website settings, check the
  "Website sale: Maintenance mode" box and type in the text shown to visitors


Usage
=====
* Try to open an elearning page as e.g. portal user when maintenance mode is on

Known issues / Roadmap
======================
* Because of ``website_sale_maintenance_mode`` dependency the moduleis not suitable in the
  case where your installation only uses elearning but not ecommerce  

Credits
=======

Contributors
------------

* Timo Talvitie <timo.talvitie@futural.fi>

Maintainer
----------

.. image:: https://futural.fi/templates/tawastrap/images/logo.png
   :alt: Futural Oy
   :target: https://futural.fi/

This module is maintained by Futural Oy
