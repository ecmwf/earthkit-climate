.. SPDX-FileCopyrightText: 2025 European Centre for Medium-Range Weather Forecasts (ECMWF)
.. SPDX-License-Identifier: Apache-2.0

Earthkit-climate documentation
==============================

.. important::

   This software is **Emerging** and subject to ECMWF's guidelines on `Software Maturity <https://github.com/ecmwf/codex/raw/refs/heads/main/Project%20Maturity>`_.


**earthkit-climate** is the package responsible for climate index calculations within the earthkit ecosystem. It provides a unified interface to established climate indicator engines such as `xclim <https://xclim.readthedocs.io/en/stable/>`_ and `icclim <https://icclim.readthedocs.io/en/stable/>`_, alongside custom and sector-specific indicators, allowing users to compute a large amount of pre-defined climate indices used by the climate science community and to define new ones.


.. grid:: 1
   :gutter: 2

   .. grid-item-card:: Why earthkit-climate?
      :img-top:  _static/earthkit-climate-grey.svg
      :link: why
      :link-type: doc
      :class-card: sd-shadow-sm

      The motivation and key features of earthkit-climate.


.. grid:: 1 1 2 2
   :gutter: 2

   .. grid-item-card:: Installation and Getting Started
      :img-top: _static/rocket.svg
      :link: getting-started
      :link-type: doc
      :class-card: sd-shadow-sm

      New to earthkit-climate? Start here with installation and a quick overview.

   .. grid-item-card:: Frequently Asked Questions
      :img-top: _static/message-question.svg
      :link: faq
      :link-type: doc
      :class-card: sd-shadow-sm

      The most common questions, answered.

   .. grid-item-card:: Tutorials
      :img-top: _static/book.svg
      :link: tutorials/index
      :link-type: doc
      :class-card: sd-shadow-sm

      Step-by-step guides to learn earthkit-climate.

   .. grid-item-card:: How-to Guides
      :img-top: _static/tool.svg
      :link: how-tos/index
      :link-type: doc
      :class-card: sd-shadow-sm

      Practical recipes for common tasks.

   .. grid-item-card:: Concepts
      :img-top: _static/bulb.svg
      :link: concepts/index
      :link-type: doc
      :class-card: sd-shadow-sm

      Understand the core ideas behind earthkit-climate.


   .. grid-item-card:: API Reference
      :img-top: _static/brackets-contain.svg
      :link: api-reference
      :link-type: doc
      :class-card: sd-shadow-sm

      Detailed documentation of all functions and classes.


**Support**

Have a feature request or found a bug? Feel free to open an
`issue <https://github.com/ecmwf/earthkit-climate/issues/new/choose>`_.


.. toctree::
   :maxdepth: 2
   :hidden:

   why

.. toctree::
   :caption: User guide
   :maxdepth: 2
   :hidden:

   getting-started
   faq
   tutorials/index
   how-tos/index
   concepts/index
   api-reference


.. toctree::
   :caption: Developer guide
   :maxdepth: 2
   :hidden:

   development


.. toctree::
   :maxdepth: 2
   :caption: Extras
   :hidden:

   release-notes/index
   bibliography
   licence
   genindex
